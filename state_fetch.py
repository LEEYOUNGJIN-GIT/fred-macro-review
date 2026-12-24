#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
국면 상태 계산 (state layer)
──────────────────────────────
expert_view 시장 갱신이 매일 쓰는 시세표와 국면 6개 지표를 같은 방식으로 계산한다.

• 시세: Yahoo chart API(B), Binance(B), 업비트(B)
• 금리·스프레드: FRED(A). API 키가 있으면 공식 API, 그다음 재무부 일별 국채 곡선(같은 원자료),
  마지막으로 fredgraph.csv를 시도하고, 모두 안 되면 저장소의 data/macro/obs/*.csv로 대체한다
  대체한 시리즈와 사유는 파일 머리와 실행 로그에 적는다
• 티커 하나가 실패해도 멈추지 않는다. 실패한 값은 N/A로 쓰고 실패 목록을 파일 머리에 적는다
• FRED 원격 실패는 시리즈별로 격리한다. 한 시리즈 실패가 다른 시리즈의 원격 조회를 막지 않는다
• FRED_API_KEY가 없으면 공식 API를 건너뛰고 fredgraph.csv를 쓴다
• 핵심 입력(^GSPC, IEF, KRW=X)이 모두 실패하면 exit 1
• 외부 패키지 없이 표준 라이브러리만 쓴다(예약 작업 세션에서 바로 실행하기 위해)

사용: python3 state_fetch.py [--out DIR] [--refresh-obs]   (기본 DIR = ./data)
출력: DIR/state_latest.md, DIR/state_latest.json
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import math
import os
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
OBS_DIR = BASE_DIR / "data" / "macro" / "obs"
CATALOG_PATH = BASE_DIR / "macro" / "series_catalog.csv"
KST = timezone(timedelta(hours=9))
UA = {"User-Agent": "Mozilla/5.0"}
FRED_API_URL = "https://api.stlouisfed.org/fred/series/observations"
FRED_CSV_URL = "https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}"
TREASURY_URL = ("https://home.treasury.gov/resource-center/data-chart-center/interest-rates/"
                "daily-treasury-rates.csv/{year}/all?type={kind}&field_tdr_date_value={year}&page&_format=csv")
TREASURY_PAR = "daily_treasury_yield_curve"
TREASURY_REAL = "daily_treasury_real_yield_curve"
# sid -> (곡선 종류, 열 이름, 되짚어 받을 연수)  FRED의 국채 상수만기 수익률은 재무부 일별 곡선이 원자료다
TREASURY_SERIES = {
    "DGS2": (TREASURY_PAR, "2 Yr", 11),
    "DGS10": (TREASURY_PAR, "10 Yr", 11),
    "DGS30": (TREASURY_PAR, "30 Yr", 11),
    "DFII10": (TREASURY_REAL, "10 YR", 11),
}

# (티커, 표시 이름, 통화)  통화가 USD면 원화 기준 일간 변화를 함께 계산한다
YAHOO = [
    ("^GSPC", "S&P500", "USD"),
    ("^IXIC", "나스닥 종합", "USD"),
    ("^NDX", "나스닥100", "USD"),
    ("^SOX", "SOX(반도체)", "USD"),
    ("RSP", "S&P500 동일가중(RSP)", "USD"),
    ("^KS11", "KOSPI", "KRW"),
    ("^KQ11", "KOSDAQ", "KRW"),
    ("005930.KS", "삼성전자", "KRW"),
    ("000660.KS", "SK하이닉스", "KRW"),
    ("^VIX", "VIX", "IDX"),
    ("^VIX3M", "VIX3M", "IDX"),
    ("IEF", "미 7-10년 국채(IEF)", "USD"),
    ("TLT", "미 20년+ 국채(TLT)", "USD"),
    ("HYG", "하이일드(HYG)", "USD"),
    ("VNQ", "미 리츠(VNQ)", "USD"),
    ("SCHD", "미 배당(SCHD)", "USD"),
    ("GLD", "금(GLD)", "USD"),
    ("CL=F", "WTI 근월물", "USD"),
    ("KRW=X", "원/달러", "FX"),
    ("DX-Y.NYB", "달러지수", "IDX"),
    ("BRL=X", "USD/BRL", "FX"),
]
FRED = [
    ("DGS2", "미 2년"), ("DGS10", "미 10년"), ("DGS30", "미 30년"),
    ("DFII10", "미 10년 실질(DFII10)"), ("T10YIE", "10년 기대인플레(T10YIE)"),
    ("BAMLH0A0HYM2", "HY OAS"), ("BAA10Y", "Baa-10Y"), ("VIXCLS", "VIX(FRED)"),
]
CORE = {"^GSPC", "IEF", "KRW=X"}


# ── 수집 ──────────────────────────────────────────────

def _get(url: str, timeout: int = 20, tries: int = 3) -> bytes:
    last = None
    for attempt in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception as exc:  # noqa: BLE001
            last = exc
            time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(str(last))


def fetch_yahoo(ticker: str) -> tuple[list[tuple[str, float]], dict]:
    """일봉 종가 2년치. 오름차순 [(YYYY-MM-DD, close)]. 마지막 봉은 장중일 수 있다."""
    url = ("https://query2.finance.yahoo.com/v8/finance/chart/"
           + urllib.parse.quote(ticker) + "?range=2y&interval=1d")
    js = json.loads(_get(url))
    res = js["chart"]["result"][0]
    tz = res.get("meta", {}).get("exchangeTimezoneName")
    gmtoff = res.get("meta", {}).get("gmtoffset", 0)
    out = []
    for ts, c in zip(res.get("timestamp") or [], res["indicators"]["quote"][0].get("close") or []):
        if c is None:
            continue
        d = datetime.fromtimestamp(ts + gmtoff, tz=timezone.utc).strftime("%Y-%m-%d")
        if out and out[-1][0] == d:
            out[-1] = (d, float(c))
        else:
            out.append((d, float(c)))
    meta = res.get("meta", {})
    reg = (meta.get("currentTradingPeriod") or {}).get("regular") or {}
    now_ts = time.time()
    today_local = datetime.fromtimestamp(now_ts + gmtoff, tz=timezone.utc).strftime("%Y-%m-%d")
    intraday = bool(out) and out[-1][0] == today_local and reg.get("start", 0) <= now_ts < reg.get("end", 0)
    return out, {"tz": tz, "intraday": intraday}


FALLBACK_SRC = "FRED(저장소 사본)"   # 원격 조회 실패로 저장소 사본(data/macro/obs/<sid>.csv)을 쓴 값
_FRED_BREAKER = 3        # 원격이 연속 이만큼 실패하면 접근 차단 환경으로 보고 남은 시리즈는 사본을 쓴다
_fred_fails_in_row = 0   # 연속 실패 수 (성공하면 0으로 돌아간다)
_fred_diag: dict[str, str] = {}   # 원격 실패 사유 (파일 머리·로그에 적는다)
_treasury_cache: dict[tuple[str, int], str] = {}   # (곡선 종류, 연도) -> CSV 본문


def _rows_from_table(raw: str) -> list[tuple[str, float]]:
    """FRED CSV(DATE,VALUE) 본문 -> [(날짜, 값)] 오름차순. '.' 같은 결측은 건너뛴다."""
    rows = []
    for r in csv.DictReader(io.StringIO(raw)):
        keys = list(r.keys())
        if len(keys) < 2:
            continue
        try:
            rows.append((r[keys[0]], float(r[keys[1]])))
        except (TypeError, ValueError):
            continue
    rows.sort()
    return rows


def _rows_from_api(raw: str) -> list[tuple[str, float]]:
    """FRED API(observations JSON) 본문 -> [(날짜, 값)] 오름차순."""
    obs = json.loads(raw).get("observations") or []
    rows = []
    for o in obs:
        v = o.get("value")
        if v in (None, "", "."):
            continue
        try:
            rows.append((o["date"], float(v)))
        except (KeyError, TypeError, ValueError):
            continue
    rows.sort()
    return rows


def _rows_from_treasury(text: str, column: str) -> list[tuple[str, float]]:
    """미 재무부 일별 국채 곡선 CSV -> [(날짜, 값)] 오름차순. 해당 만기 열이 없는 행은 건넌다."""
    rows = []
    for r in csv.DictReader(io.StringIO(text)):
        v = (r.get(column) or "").strip()
        if not v:
            continue
        try:
            d = datetime.strptime((r.get("Date") or "").strip(), "%m/%d/%Y").strftime("%Y-%m-%d")
            rows.append((d, float(v)))
        except (TypeError, ValueError):
            continue
    rows.sort()
    return rows


def _fetch_treasury(sid: str) -> list[tuple[str, float]]:
    """미 재무부 일별 국채 곡선에서 해당 만기의 관측치를 받는다(연도별 파일, 연 단위 캐시).
    FRED DGS 계열과 값이 같은 원자료다."""
    kind, column, years = TREASURY_SERIES[sid]
    this_year = datetime.now(KST).year
    rows = []
    for year in range(this_year - years + 1, this_year + 1):
        key = (kind, year)
        if key not in _treasury_cache:
            try:
                _treasury_cache[key] = _get(TREASURY_URL.format(year=year, kind=kind), timeout=20, tries=2).decode()
            except Exception:  # noqa: BLE001
                _treasury_cache[key] = ""       # 실패한 연도는 건너뛰고 다음 연도로
        rows += _rows_from_treasury(_treasury_cache[key], column)
    rows.sort()
    return rows


def _fetch_remote(sid: str) -> tuple[list[tuple[str, float]], str]:
    """원격 조회. ① FRED API(키 있을 때) → ② 재무부 국채 곡선(해당 만기가 있을 때) → ③ fredgraph.csv.
    모두 실패하면 예외(사유 포함)."""
    errors = []
    key = os.environ.get("FRED_API_KEY", "").strip()
    if key:
        try:
            url = (f"{FRED_API_URL}?series_id={urllib.parse.quote(sid)}&api_key={urllib.parse.quote(key)}"
                   "&file_type=json&observation_start=1990-01-01")
            rows = _rows_from_api(_get(url, timeout=15, tries=2).decode())
            if rows:
                return rows, "FRED API"
            errors.append("API: 관측 없음")
        except Exception as exc:  # noqa: BLE001
            errors.append(f"API: {str(exc)[:60]}")
    if sid in TREASURY_SERIES:
        try:
            rows = _fetch_treasury(sid)
            if rows:
                return rows, "Treasury.gov(국채 곡선)"
            errors.append("Treasury: 관측 없음")
        except Exception as exc:  # noqa: BLE001
            errors.append(f"Treasury: {str(exc)[:60]}")
    try:
        raw = _get(FRED_CSV_URL.format(sid=urllib.parse.quote(sid)), timeout=15, tries=2).decode()
        rows = _rows_from_table(raw)
        if rows:
            return rows, "FRED CSV"
        errors.append("CSV: 관측 없음")
    except Exception as exc:  # noqa: BLE001
        errors.append(f"CSV: {str(exc)[:60]}")
    raise RuntimeError(" / ".join(errors))


def fetch_fred(sid: str) -> tuple[list[tuple[str, float]], str]:
    """(관측, 출처표기). FRED 원격을 시리즈별로 시도하고, 그 시리즈만 실패하면
    저장소 data/macro/obs/<sid>.csv로 대체한다. 연속 3개 시리즈가 원격에서 실패하면
    접근이 차단된 환경으로 보고 남은 시리즈는 사본을 쓴다(전역 차단이 아니라 시간 절약용)."""
    global _fred_fails_in_row
    if _fred_fails_in_row < _FRED_BREAKER:
        try:
            rows, src = _fetch_remote(sid)
            _fred_fails_in_row = 0
            return rows, src
        except Exception as exc:  # noqa: BLE001
            _fred_fails_in_row += 1
            _fred_diag[sid] = str(exc)
    else:
        _fred_diag.setdefault("__breaker__", f"원격 {_FRED_BREAKER}회 연속 실패 — 남은 시리즈는 사본")
    p = OBS_DIR / f"{sid}.csv"
    if not p.exists():
        prev = _fred_diag.get(sid, "")
        _fred_diag[sid] = (prev + " / " if prev else "") + "저장소 사본 없음"
        return [], "N/A"
    return _rows_from_table(p.read_text(encoding="utf-8")), FALLBACK_SRC


def refresh_obs_copies(series: list[tuple[str, str]]) -> int:
    """모형 카탈로그(macro/series_catalog.csv)가 관리하지 않는 FRED 시리즈의 data/macro/obs 사본을
    원격에서 받아 갱신한다. 모형 파이프라인(fetch_history.py)이 소유한 파일은 건드리지 않는다.
    전체 이력을 받아 원자적으로 교체하므로 사본이 낡은 채로 남지 않는다."""
    managed: set[str] = set()
    if CATALOG_PATH.exists():
        with open(CATALOG_PATH, encoding="utf-8") as f:
            managed = {r["series_id"] for r in csv.DictReader(f) if r.get("series_id")}
    OBS_DIR.mkdir(parents=True, exist_ok=True)
    written, skipped = [], []
    for sid, _ in series:
        if sid in managed:
            continue
        try:
            rows, src = _fetch_remote(sid)
        except Exception as exc:  # noqa: BLE001
            skipped.append(f"{sid}({str(exc)[:60]})")
            continue
        p = OBS_DIR / f"{sid}.csv"
        tmp = p.with_suffix(".csv.tmp")
        with open(tmp, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["date", "value"])
            w.writerows((d, f"{v:g}") for d, v in rows)
        os.replace(tmp, p)
        written.append(f"{sid}({len(rows)}행·{src})")
    print(f"obs 사본 갱신: {len(written)}건 {written}" + (f" / 실패 {skipped}" if skipped else ""))
    return 0 if not skipped else 1


def fetch_crypto() -> dict:
    out = {}
    try:
        k = json.loads(_get("https://data-api.binance.vision/api/v3/klines?symbol=BTCUSDT&interval=1d&limit=400"))
        closes = [(datetime.fromtimestamp(x[0] / 1000, tz=timezone.utc).strftime("%Y-%m-%d"), float(x[4])) for x in k[:-1]]
        flag, thr = tail_flag(closes)
        out["btc_tail_1pct"], out["btc_tail_thr"] = flag, thr
        out["btc_prev_chg"] = ret_n(closes, 1)
        out["btc_prev_close"] = float(k[-2][4])
        out["btc_last"] = float(k[-1][4])
        out["btc_prev_date"] = datetime.fromtimestamp(k[-2][0] / 1000, tz=timezone.utc).strftime("%Y-%m-%d")
    except Exception as exc:  # noqa: BLE001
        out["btc_error"] = str(exc)[:80]
    try:
        t = json.loads(_get("https://api.upbit.com/v1/ticker?markets=KRW-USDT,KRW-BTC"))
        for x in t:
            out[x["market"]] = float(x["trade_price"])
    except Exception as exc:  # noqa: BLE001
        out["upbit_error"] = str(exc)[:80]
    return out


# ── 계산 ──────────────────────────────────────────────

def pct(a, b):
    return None if a is None or b in (None, 0) else (a / b - 1) * 100


def ret_n(s, n):
    return pct(s[-1][1], s[-1 - n][1]) if len(s) > n else None


def diff_n(s, n):
    return s[-1][1] - s[-1 - n][1] if len(s) > n else None


def daily_returns(s):
    return {s[i][0]: s[i][1] / s[i - 1][1] - 1 for i in range(1, len(s)) if s[i - 1][1]}


def corr(xs, ys):
    n = len(xs)
    if n < 10:
        return None
    mx, my = sum(xs) / n, sum(ys) / n
    sxy = sum((a - mx) * (b - my) for a, b in zip(xs, ys))
    sx = math.sqrt(sum((a - mx) ** 2 for a in xs))
    sy = math.sqrt(sum((b - my) ** 2 for b in ys))
    return None if sx == 0 or sy == 0 else sxy / (sx * sy)


def percentile_rank(values, v):
    return None if not values else sum(1 for x in values if x <= v) / len(values) * 100


def tail_flag(s, window=252):
    """마지막 일간 변화의 절댓값이 직전 1년 분포의 상위 1%인가."""
    if len(s) < window + 2:
        return None, None
    ch = [abs(s[i][1] / s[i - 1][1] - 1) for i in range(len(s) - window - 1, len(s) - 1)]
    thr = sorted(ch)[int(len(ch) * 0.99) - 1]
    last = abs(s[-1][1] / s[-2][1] - 1)
    return last > thr, thr * 100


def tail_flag_level(s, window=252):
    """수준 변화(VIX pt, OAS %p) 기준 상위 1%."""
    if len(s) < window + 2:
        return None, None
    ch = [abs(s[i][1] - s[i - 1][1]) for i in range(len(s) - window - 1, len(s) - 1)]
    thr = sorted(ch)[int(len(ch) * 0.99) - 1]
    return abs(s[-1][1] - s[-2][1]) > thr, thr


def sma(s, n):
    return sum(v for _, v in s[-n:]) / n if len(s) >= n else None


def fmt(v, nd=2, sign=False, unit=""):
    if v is None:
        return "N/A"
    return (f"{v:+,.{nd}f}" if sign else f"{v:,.{nd}f}") + unit


def build(out_dir: Path) -> int:
    now = datetime.now(KST)
    y, ymeta, failed = {}, {}, []
    for t, _, _ in YAHOO:
        try:
            y[t], ymeta[t] = fetch_yahoo(t)
            if len(y[t]) < 30:
                raise RuntimeError("관측 부족")
        except Exception as exc:  # noqa: BLE001
            y.pop(t, None)
            failed.append(f"{t}({str(exc)[:40]})")
    f, fsrc = {}, {}
    _fred_diag.clear()
    global _fred_fails_in_row
    _fred_fails_in_row = 0
    for sid, _ in FRED:
        f[sid], fsrc[sid] = fetch_fred(sid)
        if not f[sid]:
            failed.append(f"FRED {sid}")
    diag = dict(_fred_diag)
    fred_fallback = [sid for sid, _ in FRED if fsrc.get(sid) == FALLBACK_SRC]
    breaker = "__breaker__" in diag
    warnings: list[str] = []
    if diag or fred_fallback:
        # 사본 폴백은 exit 0(값은 나옴)이지만 조용히 넘기지 않는다 — 로그 warning · 메타 · 파일 머리에 남긴다
        parts = []
        if fred_fallback:
            parts.append(f"사본 폴백 {len(fred_fallback)}/{len(FRED)}개: {', '.join(fred_fallback)}")
        if breaker:
            parts.append(f"브레이커(__breaker__): {diag['__breaker__']}")
        reasons = [f"{k}: {v}" for k, v in diag.items() if k != "__breaker__"]
        if reasons:
            parts.append("원격 실패 사유: " + " | ".join(reasons))
        msg = "FRED 직접 조회 실패 — " + " / ".join(parts)
        warnings.append(msg)
        print(f"::warning::{msg}")
        print("출처 메모: FRED 직접 조회 실패 — " + " | ".join(f"{k}: {v}" for k, v in diag.items()))
    crypto = fetch_crypto()

    if all(c not in y for c in CORE):
        print("::error::핵심 입력(^GSPC, IEF, KRW=X) 전부 실패")
        return 1

    fx = y.get("KRW=X")
    fx_ret = daily_returns(fx) if fx else {}

    # 시세표
    rows = []
    for t, name, cur in YAHOO:
        s = y.get(t)
        if not s:
            rows.append({"ticker": t, "name": name, "value": None})
            continue
        r1 = ret_n(s, 1)
        krw = None
        if cur == "USD" and r1 is not None and s[-1][0] in fx_ret:
            krw = ((1 + r1 / 100) * (1 + fx_ret[s[-1][0]]) - 1) * 100
        flag, thr = tail_flag(s) if t in ("^GSPC", "^IXIC", "^KS11", "KRW=X", "BRL=X") else (None, None)
        if t == "^VIX":
            flag, thr = tail_flag_level(s)
        rows.append({
            "ticker": t, "name": name, "value": s[-1][1], "date": s[-1][0],
            "prev_date": s[-2][0] if len(s) > 1 else None,
            "chg_1d": (diff_n(s, 1) if t in ("^VIX", "^VIX3M") else r1),
            "chg_unit": "pt" if t in ("^VIX", "^VIX3M") else "%",
            "chg_1d_krw": krw, "ret_20d": ret_n(s, 20), "ret_63d": ret_n(s, 63),
            "tail_1pct": flag, "tail_thr": thr,
            "intraday": ymeta.get(t, {}).get("intraday", False),
        })
    frows = []
    for sid, name in FRED:
        s = f.get(sid) or []
        if not s:
            frows.append({"id": sid, "name": name, "value": None})
            continue
        flag, thr = tail_flag_level(s) if sid in ("BAMLH0A0HYM2", "DGS10") else (None, None)
        frows.append({"id": sid, "name": name, "value": s[-1][1], "date": s[-1][0],
                      "chg_1d": diff_n(s, 1), "chg_21": diff_n(s, 21), "chg_63": diff_n(s, 63),
                      "src": fsrc[sid], "tail_1pct": flag, "tail_thr": thr})

    # 국면 6개
    st = {}
    sp, ief = y.get("^GSPC"), y.get("IEF")
    if sp and ief:
        rs, ri = daily_returns(sp), daily_returns(ief)
        common = sorted(set(rs) & set(ri))[-63:]
        st["corr63"] = corr([rs[d] for d in common], [ri[d] for d in common])
        st["corr63_date"] = common[-1] if common else None
    if sp and y.get("RSP"):
        st["sp_rsp_20"] = (ret_n(sp, 20) or 0) - (ret_n(y["RSP"], 20) or 0)
        st["sp_rsp_63"] = (ret_n(sp, 63) or 0) - (ret_n(y["RSP"], 63) or 0)
    if sp and y.get("^SOX"):
        st["sox_sp_20"] = (ret_n(y["^SOX"], 20) or 0) - (ret_n(sp, 20) or 0)
        st["sox_sp_63"] = (ret_n(y["^SOX"], 63) or 0) - (ret_n(sp, 63) or 0)
    d10 = f.get("DFII10") or []
    if d10:
        cut = (datetime.strptime(d10[-1][0], "%Y-%m-%d") - timedelta(days=3652)).strftime("%Y-%m-%d")
        hist = [v for d, v in d10 if d >= cut]
        st["dfii10_pctile_10y"] = percentile_rank(hist, d10[-1][1])
        st["dfii10_hist_from"] = next((d for d, _ in d10 if d >= cut), None)
    vix = y.get("^VIX")
    if vix:
        st["vix_pctile_1y"] = percentile_rank([v for _, v in vix[-252:]], vix[-1][1])
    if vix and y.get("^VIX3M"):
        st["vix_minus_vix3m"] = vix[-1][1] - y["^VIX3M"][-1][1]
    for t, k in (("^GSPC", "sp"), ("^KS11", "kospi"), ("^IXIC", "ixic")):
        s = y.get(t)
        if s and len(s) >= 200:
            hi = max(v for _, v in s[-252:])
            st[f"{k}_dd_252"] = pct(s[-1][1], hi)
            st[f"{k}_vs_200dma"] = pct(s[-1][1], sma(s, 200))
    if fx:
        st["krw_1w"], st["krw_1m"], st["krw_3m"] = ret_n(fx, 5), ret_n(fx, 21), ret_n(fx, 63)
    if y.get("DX-Y.NYB"):
        st["dxy_1m"], st["dxy_3m"] = ret_n(y["DX-Y.NYB"], 21), ret_n(y["DX-Y.NYB"], 63)
    if y.get("HYG"):
        st["hyg_1m"], st["hyg_3m"] = ret_n(y["HYG"], 21), ret_n(y["HYG"], 63)
    if fx and "KRW-USDT" in crypto:
        st["usdt_premium"] = pct(crypto["KRW-USDT"], fx[-1][1])

    payload = {"generated_kst": now.strftime("%Y-%m-%d %H:%M"), "failed": failed,
               "warnings": warnings,
               "fred_diag": diag,
               "fred_fallback": fred_fallback,
               "fred_fallback_breaker": breaker,
               "prices": rows, "fred": frows, "state": st, "crypto": crypto}
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "state_latest.json").write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
    (out_dir / "state_latest.md").write_text(render_md(payload), encoding="utf-8")
    print(f"state_latest 작성: 실패 {len(failed)}건 {failed}" + (
        f" / FRED 사본 폴백 {len(fred_fallback)}건 {fred_fallback}" if fred_fallback else ""))
    return 0


def render_md(p: dict) -> str:
    st = p["state"]
    diag = p.get("fred_diag") or {}
    fallback = p.get("fred_fallback") or []
    breaker = p.get("fred_fallback_breaker")
    meta_lines: list[str] = []
    if fallback or breaker or diag:
        detail = (f"사본 폴백 {len(fallback)}개({', '.join(fallback)})" if fallback else "사본 폴백 없음")
        if breaker:
            detail += " · 브레이커(__breaker__) 발동 — 남은 시리즈는 원격 시도 없이 사본"
        meta_lines.append(f"⚠ FRED 직접 조회 실패 — {detail}")
    if diag:
        meta_lines.append("출처 메모: FRED 직접 조회 실패 — " + " | ".join(f"{k}: {v}" for k, v in diag.items()))
    if meta_lines:
        meta_lines.append("")
    L = ["# 국면 상태 (state layer)\n",
         f"생성: {p['generated_kst']} KST | 시세 Yahoo·Binance·업비트(B), 금리·스프레드 FRED·미 재무부(A)",
         "값 옆 (장중)은 정규장이 진행 중인 미확정 값이다. 원화 기준 변화는 같은 날짜의 KRW=X 일간 변화로 근사한다.",
         f"실패: {', '.join(p['failed']) if p['failed'] else '없음'}",
         *meta_lines] + [ ""] + [
         "## 국면 6개\n",
         "| 국면 | 지표 | 값 |", "| --- | --- | --- |",
         f"| 1. 주식-채권 상관 | S&P500·IEF 일간수익률 63거래일 상관 | {fmt(st.get('corr63'))} ({st.get('corr63_date') or '-'}) |",
         f"| 2. 쏠림 | S&P500-RSP 상대수익 20일 / 63일 | {fmt(st.get('sp_rsp_20'), sign=True, unit='%p')} / {fmt(st.get('sp_rsp_63'), sign=True, unit='%p')} |",
         f"| 2. 쏠림 | SOX-S&P500 상대수익 20일 / 63일 | {fmt(st.get('sox_sp_20'), sign=True, unit='%p')} / {fmt(st.get('sox_sp_63'), sign=True, unit='%p')} |",
         f"| 3. 실질금리 | DFII10 10년 백분위 (표본 시작 {st.get('dfii10_hist_from') or '-'}) | {fmt(st.get('dfii10_pctile_10y'), 0, unit='%')} |",
         f"| 4. 신용 | HYG 1개월 / 3개월 | {fmt(st.get('hyg_1m'), sign=True, unit='%')} / {fmt(st.get('hyg_3m'), sign=True, unit='%')} |",
         f"| 5. 변동성 | VIX 1년 백분위 / VIX-VIX3M | {fmt(st.get('vix_pctile_1y'), 0, unit='%')} / {fmt(st.get('vix_minus_vix3m'), sign=True)} (양수=역전) |",
         f"| 5. 추세 | S&P500 252일 고점 대비 / 200일선 대비 | {fmt(st.get('sp_dd_252'), 1, unit='%')} / {fmt(st.get('sp_vs_200dma'), 1, sign=True, unit='%')} |",
         f"| 5. 추세 | 나스닥 종합 252일 고점 대비 / 200일선 대비 | {fmt(st.get('ixic_dd_252'), 1, unit='%')} / {fmt(st.get('ixic_vs_200dma'), 1, sign=True, unit='%')} |",
         f"| 5. 추세 | KOSPI 252일 고점 대비 / 200일선 대비 | {fmt(st.get('kospi_dd_252'), 1, unit='%')} / {fmt(st.get('kospi_vs_200dma'), 1, sign=True, unit='%')} |",
         f"| 6. 원화 | 원/달러 1주 / 1개월 / 3개월 (+는 원화 약세) | {fmt(st.get('krw_1w'), sign=True, unit='%')} / {fmt(st.get('krw_1m'), sign=True, unit='%')} / {fmt(st.get('krw_3m'), sign=True, unit='%')} |",
         f"| 6. 원화 | 달러지수 1개월 / 3개월 | {fmt(st.get('dxy_1m'), sign=True, unit='%')} / {fmt(st.get('dxy_3m'), sign=True, unit='%')} |",
         "\n## 시세표\n",
         "| 항목 | 값 | 기준일 | 일간 | 원화 기준 일간 | 20일 | 63일 | 1년 상위 1% 변동 |",
         "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    for r in p["prices"]:
        if r.get("value") is None:
            L.append(f"| {r['name']} | N/A | - | - | - | - | - | - |")
            continue
        tail = "-" if r["tail_1pct"] is None else (f"예(경계 {r['tail_thr']:.2f})" if r["tail_1pct"] else "아니오")
        st_mark = " (장중)" if r.get("intraday") else ""
        L.append(f"| {r['name']} | {fmt(r['value'])}{st_mark} | {r['date']} | {fmt(r['chg_1d'], sign=True, unit=r['chg_unit'])} "
                 f"| {fmt(r['chg_1d_krw'], sign=True, unit='%')} | {fmt(r['ret_20d'], 1, sign=True, unit='%')} "
                 f"| {fmt(r['ret_63d'], 1, sign=True, unit='%')} | {tail} |")
    L += ["\n## 금리·스프레드 (FRED)\n",
          "| 항목 | 값 | 기준일 | 전일 | 1개월(21관측) | 3개월(63관측) | 출처 | 1년 상위 1% 변동 |",
          "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    for r in p["fred"]:
        if r.get("value") is None:
            L.append(f"| {r['name']} | N/A | - | - | - | - | - | - |")
            continue
        tail = "-" if r["tail_1pct"] is None else (f"예(경계 {r['tail_thr']:.2f})" if r["tail_1pct"] else "아니오")
        L.append(f"| {r['name']} | {fmt(r['value'])} | {r['date']} | {fmt(r['chg_1d'], sign=True)} "
                 f"| {fmt(r['chg_21'], sign=True)} | {fmt(r['chg_63'], sign=True)} | {r['src']} | {tail} |")
    c = p["crypto"]
    L += ["\n## 디지털자산\n",
          f"- BTC/USDT 전일 확정 종가 {fmt(c.get('btc_prev_close'), 0)} ({c.get('btc_prev_date', '-')}, 일간 {fmt(c.get('btc_prev_chg'), sign=True, unit='%')}, "
          f"1년 상위 1% 변동 {'-' if c.get('btc_tail_1pct') is None else ('예' if c['btc_tail_1pct'] else '아니오')}), 현재 {fmt(c.get('btc_last'), 0)} (Binance, UTC 일봉)",
          f"- 업비트 KRW-BTC {fmt(c.get('KRW-BTC'), 0)}, KRW-USDT {fmt(c.get('KRW-USDT'), 0)}",
          f"- 테더 원화 프리미엄(업비트 KRW-USDT / Yahoo 원/달러) {fmt(st.get('usdt_premium'), sign=True, unit='%')}"]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(BASE_DIR / "data"))
    ap.add_argument("--refresh-obs", action="store_true",
                    help="카탈로그가 관리하지 않는 FRED 시리즈의 data/macro/obs 사본만 갱신하고 끝낸다")
    a = ap.parse_args()
    if a.refresh_obs:
        sys.exit(refresh_obs_copies(FRED))
    sys.exit(build(Path(a.out)))
