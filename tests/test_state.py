#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tests/test_state.py - state_fetch.py 검증 (pytest 없이도 `python tests/test_state.py`로 실행된다)

이 테스트가 지키는 것
  [격리]   FRED 시리즈 하나가 실패해도 뒤 시리즈의 원격 조회가 막히지 않는다
           (예전 _FRED_DOWN 전역 플래그는 첫 실패로 FRED 블록 전체를 사본으로 바꿨다)
  [폴백]   원격이 안 되면 data/macro/obs/<sid>.csv로 대체하고, 사본이 없으면 N/A로 남긴다
  [사본]   --refresh-obs는 모형 카탈로그가 관리하지 않는 시리즈(DGS30)의 사본만 갱신한다
  [표시]   미 30년이 N/A가 아니라 수치로 렌더된다
  [폴백표시] fred_diag·__breaker__·사본 폴백이 있으면 exit 0이어도 ::warning::을 출력하고
           state_latest.json(fred_fallback·fred_fallback_breaker·warnings)과
           state_latest.md 머리에 폴백 시리즈를 남긴다(failed:[]로 조용히 넘기지 않는다)
모든 데이터는 합성이라 네트워크가 필요 없다.
"""
from __future__ import annotations

import contextlib
import csv
import io
import json
import os
import sys
import tempfile
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import state_fetch as S  # noqa: E402


def _reset() -> None:
    S._fred_fails_in_row = 0
    S._fred_diag.clear()


def _write_copy(obs_dir: Path, sid: str, last: float = 5.42) -> Path:
    obs_dir.mkdir(parents=True, exist_ok=True)
    p = obs_dir / f"{sid}.csv"
    p.write_text(f"date,value\n2026-12-02,{last - 0.05}\n2026-12-03,{last}\n", encoding="utf-8")
    return p


class _Remote:
    """_fetch_remote 대역. down 집합에 든 시리즈만 실패한다."""

    def __init__(self, down=(), value=5.42):
        self.down = set(down)
        self.value = value
        self.calls = []

    def __call__(self, sid: str):
        self.calls.append(sid)
        if sid in self.down:
            raise RuntimeError("API: timed out / CSV: HTTP Error 403")
        return [("2026-12-02", self.value - 0.05), ("2026-12-03", self.value)], "FRED API"


def test_rows_from_api_skips_missing_and_sorts():
    raw = ('{"observations":[{"date":"2026-12-03","value":"5.42"},'
           '{"date":"2026-12-01","value":"."},{"date":"2026-12-02","value":"5.40"}]}')
    rows = S._rows_from_api(raw)
    assert rows == [("2026-12-02", 5.40), ("2026-12-03", 5.42)]


def test_series_failure_does_not_stop_later_series():
    """DGS30 실패가 뒤 시리즈(DFII10 등)의 원격 조회를 막지 않아야 한다."""
    with tempfile.TemporaryDirectory() as d:
        obs = Path(d)
        _write_copy(obs, "DGS30")
        _reset()
        remote = _Remote(down={"DGS30"})
        saved_remote, saved_obs = S._fetch_remote, S.OBS_DIR
        S._fetch_remote, S.OBS_DIR = remote, obs
        try:
            out = {sid: S.fetch_fred(sid) for sid, _ in S.FRED}
        finally:
            S._fetch_remote, S.OBS_DIR = saved_remote, saved_obs
        assert out["DGS2"][1] == "FRED API"
        assert out["DGS30"][1] == "FRED(저장소 사본)" and out["DGS30"][0][-1][1] == 5.42
        # DGS30 뒤에 오는 시리즈도 원격에서 받아야 한다 (전역 차단 금지)
        assert out["DFII10"][1] == "FRED API", out["DFII10"]
        assert out["VIXCLS"][1] == "FRED API"
        assert "DGS30" in S._fred_diag and "403" in S._fred_diag["DGS30"]


def test_missing_copy_falls_back_to_na():
    with tempfile.TemporaryDirectory() as d:
        _reset()
        saved_remote, saved_obs = S._fetch_remote, S.OBS_DIR
        S._fetch_remote, S.OBS_DIR = _Remote(down={"DGS30"}), Path(d)
        try:
            rows, src = S.fetch_fred("DGS30")
        finally:
            S._fetch_remote, S.OBS_DIR = saved_remote, saved_obs
        assert rows == [] and src == "N/A"
        assert "저장소 사본 없음" in S._fred_diag["DGS30"]


def test_breaker_after_three_consecutive_failures():
    """원격이 통째로 막힌 환경에서는 3회 연속 실패 뒤 사본을 쓴다(시간 절약)."""
    with tempfile.TemporaryDirectory() as d:
        obs = Path(d)
        for sid, _ in S.FRED:
            _write_copy(obs, sid)
        _reset()
        remote = _Remote(down={sid for sid, _ in S.FRED})
        saved_remote, saved_obs = S._fetch_remote, S.OBS_DIR
        S._fetch_remote, S.OBS_DIR = remote, obs
        try:
            out = {sid: S.fetch_fred(sid) for sid, _ in S.FRED}
        finally:
            S._fetch_remote, S.OBS_DIR = saved_remote, saved_obs
        assert len(remote.calls) == S._FRED_BREAKER, remote.calls
        assert all(src == "FRED(저장소 사본)" for _, src in out.values())
        assert "__breaker__" in S._fred_diag


def test_refresh_obs_copies_only_touches_unmanaged_series():
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        obs = root / "obs"
        cat = root / "series_catalog.csv"
        cat.write_text("series_id,name_kr,freq,lag_days,roles,chg,start,expected_start,min_rows,max_ffill,known_limit,source,ecos\n"
                       "DGS10,미국채 10년물,D,1,display,diff,1990-01-01,1990-01-02,9000,10,,fred,\n"
                       "DGS30,미국채 30년물,D,1,display,diff,1990-01-01,1990-01-02,9000,10,,fred,\n",
                       encoding="utf-8")
        _write_copy(obs, "DGS10", last=5.08)
        before = (obs / "DGS10.csv").read_text(encoding="utf-8")
        saved_remote, saved_obs, saved_cat = S._fetch_remote, S.OBS_DIR, S.CATALOG_PATH
        S._fetch_remote, S.OBS_DIR, S.CATALOG_PATH = _Remote(), obs, cat
        try:
            rc = S.refresh_obs_copies(S.FRED)
        finally:
            S._fetch_remote, S.OBS_DIR, S.CATALOG_PATH = saved_remote, saved_obs, saved_cat
        assert (obs / "DGS10.csv").read_text(encoding="utf-8") == before, "카탈로그 관리 파일은 건드리지 않는다"
        # DGS30이 카탈로그에 있으면 여기서도 건너뛴다
        assert not (obs / "DGS30.csv").exists()
        assert rc == 0
        # 카탈로그에서 빠진 시리즈는 사본이 만들어진다
        cat.write_text("series_id,name_kr,freq,lag_days,roles,chg,start,expected_start,min_rows,max_ffill,known_limit,source,ecos\n"
                       "DGS10,미국채 10년물,D,1,display,diff,1990-01-01,1990-01-02,9000,10,,fred,\n",
                       encoding="utf-8")
        S._fetch_remote, S.OBS_DIR, S.CATALOG_PATH = _Remote(), obs, cat
        try:
            rc = S.refresh_obs_copies(S.FRED)
        finally:
            S._fetch_remote, S.OBS_DIR, S.CATALOG_PATH = saved_remote, saved_obs, saved_cat
        assert rc == 0
        dgs30 = obs / "DGS30.csv"
        assert dgs30.exists()
        with open(dgs30, encoding="utf-8") as f:
            rows = list(csv.reader(f))
        assert rows[0] == ["date", "value"] and rows[-1][0] == "2026-12-03" and float(rows[-1][1]) == 5.42


def _payload(**over) -> dict:
    p = {
        "generated_kst": "2026-12-06 14:00",
        "failed": [],
        "fred_diag": {},
        "prices": [],
        "fred": [{"id": "DGS30", "name": "미 30년", "value": 5.42, "date": "2026-12-03",
                  "chg_1d": 0.02, "chg_21": 0.11, "chg_63": 0.68,
                  "src": "FRED API", "tail_1pct": None, "tail_thr": None}],
        "state": {},
        "crypto": {},
    }
    p.update(over)
    return p


def test_rows_from_treasury_parses_date_and_skips_missing():
    text = ('Date,"2 Yr","10 Yr","30 Yr"\n'
            '12/03/2026,4.86,5.08,5.42\n'
            '12/02/2026,4.86,5.07,5.42\n'
            '12/01/2026,4.84,5.06,\n')
    rows = S._rows_from_treasury(text, "30 Yr")
    assert rows == [("2026-12-02", 5.42), ("2026-12-03", 5.42)]
    assert S._rows_from_treasury(text, "없는 열") == []


def test_treasury_curve_used_when_fred_paths_fail():
    """러너에서 fredgraph.csv가 막혀도 재무부 국채 곡선으로 실수치를 받아야 한다."""
    saved_key = os.environ.pop("FRED_API_KEY", None)
    saved_get, saved_cache = S._get, dict(S._treasury_cache)
    text = 'Date,"2 Yr","10 Yr","30 Yr"\n12/03/2026,4.86,5.08,5.42\n'
    S._get = lambda *a, **k: (_ for _ in ()).throw(RuntimeError("CSV: The read operation timed out"))
    S._treasury_cache.clear()
    try:
        # 연도별 파일은 한 번만 받아 캐시한다
        for year in range(2016, datetime_now_year() + 1):
            S._treasury_cache[(S.TREASURY_PAR, year)] = text
        rows, src = S._fetch_remote("DGS30")
        assert src.startswith("Treasury.gov"), src
        assert rows[-1] == ("2026-12-03", 5.42)
    finally:
        S._get, S._treasury_cache = saved_get, saved_cache
        if saved_key is not None:
            os.environ["FRED_API_KEY"] = saved_key


def datetime_now_year() -> int:
    return S.datetime.now(S.KST).year


def test_render_md_shows_30y_value_not_na():
    md = S.render_md(_payload())
    assert "| 미 30년 | 5.42 | 2026-12-03 | +0.02 | +0.11 | +0.68 | FRED API | - |" in md
    assert "미 30년 | N/A" not in md
    assert "출처 메모" not in md


def test_render_md_notes_remote_failures():
    md = S.render_md(_payload(fred_diag={"DGS30": "API: timed out / CSV: HTTP Error 403"}))
    assert "출처 메모: FRED 직접 조회 실패 — DGS30: API: timed out / CSV: HTTP Error 403" in md


def test_render_md_lists_fred_fallback_series_and_breaker():
    md = S.render_md(_payload(
        fred_diag={"__breaker__": "원격 3회 연속 실패 — 남은 시리즈는 사본"},
        fred_fallback=["T10YIE", "BAMLH0A0HYM2", "BAA10Y"],
        fred_fallback_breaker=True,
    ))
    assert "⚠ FRED 직접 조회 실패 — 사본 폴백 3개(T10YIE, BAMLH0A0HYM2, BAA10Y)" in md
    assert "브레이커(__breaker__) 발동" in md


def _fake_yahoo(ticker: str):
    """CORE(^GSPC·IEF·KRW=X)를 포함해 모든 티커가 60관측을 돌려준다."""
    rows = [(f"2026-09-{i:02d}", 100.0 + i) for i in range(1, 31)] + \
           [(f"2026-10-{i:02d}", 130.0 + i) for i in range(1, 31)]
    return rows, {"tz": "UTC", "intraday": False}


def _run_build(obs: Path, remote) -> tuple[int, str, dict, str]:
    """build()를 합성 Yahoo·crypto·FRED 원격으로 실행해 (rc, 로그, json, md)를 돌려준다."""
    out = obs.parent / "out"
    saved = (S._fetch_remote, S.OBS_DIR, S.fetch_yahoo, S.fetch_crypto)
    S._fetch_remote, S.OBS_DIR = remote, obs
    S.fetch_yahoo, S.fetch_crypto = _fake_yahoo, (lambda: {})
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            rc = S.build(out)
    finally:
        S._fetch_remote, S.OBS_DIR, S.fetch_yahoo, S.fetch_crypto = saved
    payload = json.loads((out / "state_latest.json").read_text(encoding="utf-8"))
    return rc, buf.getvalue(), payload, (out / "state_latest.md").read_text(encoding="utf-8")


def test_build_records_partial_fred_fallback_with_warning():
    with tempfile.TemporaryDirectory() as d:
        obs = Path(d) / "obs"
        for sid, _ in S.FRED:
            _write_copy(obs, sid)
        _reset()
        rc, log, payload, md = _run_build(obs, _Remote(down={"DGS30"}))
        assert rc == 0
        assert "::warning::" in log and "사본 폴백" in log and "DGS30" in log
        assert payload["fred_fallback"] == ["DGS30"]
        assert payload["fred_fallback_breaker"] is False
        assert payload["warnings"] and "DGS30" in payload["warnings"][0]
        # 값은 사본으로 나오므로 failed에는 잡히지 않지만, 폴백 사실은 별도로 남는다
        assert payload["failed"] == []
        assert any(r["id"] == "DGS30" and r["src"] == S.FALLBACK_SRC for r in payload["fred"])
        assert "⚠ FRED 직접 조회 실패 — 사본 폴백 1개(DGS30)" in md


def test_build_records_breaker_fallback_for_all_series():
    with tempfile.TemporaryDirectory() as d:
        obs = Path(d) / "obs"
        for sid, _ in S.FRED:
            _write_copy(obs, sid)
        _reset()
        rc, log, payload, md = _run_build(obs, _Remote(down={sid for sid, _ in S.FRED}))
        assert rc == 0
        assert "::warning::" in log and "__breaker__" in log
        assert payload["fred_fallback_breaker"] is True
        assert payload["fred_fallback"] == [sid for sid, _ in S.FRED]
        assert payload["warnings"]
        assert "브레이커(__breaker__) 발동" in md


def test_build_without_fallback_emits_no_warning():
    with tempfile.TemporaryDirectory() as d:
        obs = Path(d) / "obs"
        _reset()
        rc, log, payload, md = _run_build(obs, _Remote())
        assert rc == 0
        assert "::warning::" not in log
        assert payload["fred_fallback"] == [] and payload["warnings"] == []
        assert "FRED 직접 조회 실패" not in md


def main() -> int:
    tests = [(n, f) for n, f in globals().items() if n.startswith("test_") and callable(f)]
    fails = 0
    for name, fn in tests:
        try:
            fn()
            print(f"  통과  {name}")
        except Exception:                                              # noqa: BLE001
            fails += 1
            print(f"  실패  {name}")
            traceback.print_exc()
    print(f"\n{len(tests) - fails}/{len(tests)} 통과")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
