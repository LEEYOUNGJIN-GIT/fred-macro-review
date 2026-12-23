#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tests/test_av.py - av_fetch.py fetch_all 통과 기준 검증
(pytest 없이도 `python tests/test_av.py`로 실행된다)

이 테스트가 지키는 것
  [재시도]  Alpha Vantage rate-limit 응답으로 _get_av가 한 번 재시도하면
            _call_counter가 EXPECTED_API_CALLS(12)를 넘는다(예: 13). 이때 모든
            시리즈가 채워졌다면 실패가 아니다(2026-12-23 run 51218934606 회귀 방지).
  [누락]    시리즈가 비어 있거나 빠지면 여전히 실패해야 한다.
모든 데이터는 합성이라 네트워크가 필요 없다.
"""
from __future__ import annotations

import contextlib
import io
import sys
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import av_fetch as A  # noqa: E402

FX_SID = {"KRW": "AV_USDKRW", "JPY": "AV_USDJPY", "CNY": "AV_USDCNY"}
EQ_SID = {"GLD": "AV_GOLD_SPOT", "SLV": "AV_SILVER_SPOT"}
CR_SID = {"BTC": "AV_BTCUSD", "ETH": "AV_ETHUSD"}


def _obs():
    return [{"date": "2026-12-23", "value": 1.0}]


def _install_fakes(extra_retry_on: str | None = None, drop: str | None = None):
    """fetch_* 함수를 합성 데이터로 바꾼다. 실제 _get_av처럼 시도마다 _record_call을 부른다."""
    calls = {"n": 0}

    def _fake(sid: str, retry: bool = False):
        calls["n"] += 1
        A._record_call()
        if retry:
            # _get_av 안에서 rate-limit 응답을 받아 한 번 더 시도한 상황
            calls["n"] += 1
            A._record_call()
        if sid == drop:
            return []
        return _obs()

    def eq(sym: str):
        return _fake(EQ_SID[sym])

    def com(name: str):
        return _fake(f"AV_{name}", retry=(name == extra_retry_on))

    def fx(from_sym: str, to_sym: str):
        return _fake(FX_SID[to_sym])

    def cr(sym: str):
        return _fake(CR_SID[sym])

    A.fetch_equity_daily = eq
    A.fetch_commodity = com
    A.fetch_fx = fx
    A.fetch_crypto = cr
    return calls


def _run_fetch_all():
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        out = A.fetch_all()
    return out, buf.getvalue()


def test_retry_call_count_over_expected_passes():
    # ALUMINUM 재시도 1회 → 13 calls (실제 2026-12-23 실패 로그와 같은 상황)
    _install_fakes(extra_retry_on="ALUMINUM")
    out, log = _run_fetch_all()
    assert A._call_counter == A.EXPECTED_API_CALLS + 1, A._call_counter
    assert set(out) == set(A.REG), set(out) ^ set(A.REG)
    assert all(out[sid] for sid in A.REG)
    assert "retry" in log and str(A.EXPECTED_API_CALLS + 1) in log


def test_exact_call_count_passes():
    _install_fakes()
    out, _ = _run_fetch_all()
    assert A._call_counter == A.EXPECTED_API_CALLS
    assert set(out) == set(A.REG)


def test_missing_series_still_fails():
    _install_fakes(drop="AV_COPPER")
    try:
        _run_fetch_all()
    except RuntimeError as exc:
        assert "AV_COPPER" in str(exc), str(exc)
    else:
        raise AssertionError("빈 시리즈가 있는데 fetch_all이 실패하지 않음")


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
