#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Global Macro Layer — World Bank / OECD / IMF / ECB (no API keys)
────────────────────────────────────────────────────────────────
• 12 series (6 WB + 3 OECD CLI + 1 IMF BOP + 2 ECB)
• FRED·Market 레이어와 merge 없음 — 글로벌 거시 보조
• 50% 미만 성공 시 중단 (fred_fetch.py와 동일)
"""
from __future__ import annotations

import os
import random
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pandas as pd
import requests

# ═══════════════════════════════════════════════════════════
# 1. 환경 설정
# ═══════════════════════════════════════════════════════════

REQUEST_DELAY = 0.5
MAX_RETRIES = 3
RETRY_BACKOFF = 2.0
# ── 통과 기준 ──
# 예전에는 성공률 50%(12개 중 6개)만 넘으면 통과였다. 2026-12-04 19:41 실행은
# OECD CLI 3종·ECB EURUSD가 빠진 8/12로 초록불 커밋됐고, filter_successful()이
# 실패 시리즈를 리포트에서 삭제해 흔적도 남지 않았다.
# 이제는 실패를 리포트(⚠ 목록)와 GitHub 경고 주석에 남기고, 허용치를 넘으면 exit 1.
MAX_FAILED_SERIES = 2        # 허용 실패 건수: 단일 제공처 일시 장애(ECB 2종 등)는 견디고,
                             # World Bank(6종)·OECD(3종)처럼 뭉텅이로 빠지면 실패 처리
HTTP_TIMEOUT = (10, 45)   # (connect, read) — WB는 느릴 때 20초에서 끊기던 문제

END_DATE = datetime.now(timezone.utc).strftime("%Y-%m-%d")
START_DATE = (datetime.now(timezone.utc) - timedelta(days=1095)).strftime("%Y-%m-%d")
WB_START_YEAR = int(START_DATE[:4])
WB_END_YEAR = int(END_DATE[:4])

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
HISTORY_DIR = DATA_DIR / "global_history"

NOTE_PREFIX = "⚠ 글로벌 보조지표. 공식 거시는 fred_latest.md."


def _note(desc: str, limit: str = "") -> str:
    s = f"{NOTE_PREFIX} {desc}."
    if limit:
        s += f" {limit}."
    return s


_SESSION: requests.Session | None = None
_UA = "fred-macro-review/1.0 (github actions global_fetch)"


def _session() -> requests.Session:
    """커넥션 풀을 재사용한다(매 시도마다 TLS 핸드셰이크 반복 방지)."""
    global _SESSION
    if _SESSION is None:
        s = requests.Session()
        s.trust_env = False
        _SESSION = s
    return _SESSION


def _get_json(url: str, *, params: dict | None = None, headers: dict | None = None) -> dict | list:
    last_err: Exception | None = None
    hdrs = {"User-Agent": _UA, "Accept": "application/json"}
    if headers:
        hdrs.update(headers)
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            r = _session().get(url, params=params, headers=hdrs, timeout=HTTP_TIMEOUT)
            r.raise_for_status()
            return r.json()
        except Exception as e:
            last_err = e
            if attempt < MAX_RETRIES:
                delay = min(RETRY_BACKOFF ** attempt, 15.0) + random.uniform(0, 1.0)
                print(f" retry {attempt}/{MAX_RETRIES - 1} in {delay:.1f}s", end="", flush=True)
                time.sleep(delay)
    raise last_err  # type: ignore[misc]


def _sdmx_structure(payload: dict) -> dict:
    """SDMX-JSON 1.0은 data.structure, 3.0은 data.structures[0]을 쓴다.

    OECD(1.0)에서는 'structure', IMF(3.0)에서는 'structures'가 오므로 둘 다 받는다.
    """
    if isinstance(payload.get("structure"), dict):
        return payload["structure"]
    data = payload.get("data")
    if isinstance(data, dict):
        if isinstance(data.get("structure"), dict):
            return data["structure"]
        structures = data.get("structures")
        if isinstance(structures, list) and structures and isinstance(structures[0], dict):
            return structures[0]
    errors = payload.get("errors")
    if errors:
        raise ValueError(f"SDMX error payload: {str(errors)[:200]}")
    raise ValueError(f"no SDMX structure in response (keys={list(payload)[:5]})")


def _obs_value(raw) -> float | None:
    """SDMX observations: [value, attr...] 또는 value."""
    v = raw[0] if isinstance(raw, (list, tuple)) and raw else raw
    if v is None:
        return None
    return float(v)


# ═══════════════════════════════════════════════════════════
# 2. 시리즈 레지스트리 (12개)
# ═══════════════════════════════════════════════════════════

REG = {
    "WB_KR_GDP_GROWTH": {
        "cat": "G01_성장",
        "kr": "한국 실질 GDP 성장률",
        "en": "Korea Real GDP Growth",
        "freq": "A",
        "unit": "%",
        "src": "World Bank",
        "tf": "level",
        "provider": "worldbank",
        "note": _note("연간 YoY", "World Bank NY.GDP.MKTP.KD.ZG"),
    },
    "WB_US_GDP_GROWTH": {
        "cat": "G01_성장",
        "kr": "미국 실질 GDP 성장률",
        "en": "US Real GDP Growth",
        "freq": "A",
        "unit": "%",
        "src": "World Bank",
        "tf": "level",
        "provider": "worldbank",
        "note": _note("연간 YoY", "World Bank NY.GDP.MKTP.KD.ZG"),
    },
    "WB_KR_CPI": {
        "cat": "G02_물가",
        "kr": "한국 CPI 인플레이션",
        "en": "Korea CPI Inflation",
        "freq": "A",
        "unit": "%",
        "src": "World Bank",
        "tf": "level",
        "provider": "worldbank",
        "note": _note("연간", "World Bank FP.CPI.TOTL.ZG"),
    },
    "WB_US_CPI": {
        "cat": "G02_물가",
        "kr": "미국 CPI 인플레이션",
        "en": "US CPI Inflation",
        "freq": "A",
        "unit": "%",
        "src": "World Bank",
        "tf": "level",
        "provider": "worldbank",
        "note": _note("연간", "World Bank FP.CPI.TOTL.ZG"),
    },
    "WB_KR_UNEMP": {
        "cat": "G03_노동",
        "kr": "한국 실업률",
        "en": "Korea Unemployment Rate",
        "freq": "A",
        "unit": "%",
        "src": "World Bank",
        "tf": "level",
        "provider": "worldbank",
        "note": _note("연간", "World Bank SL.UEM.TOTL.ZS"),
    },
    "WB_US_UNEMP": {
        "cat": "G03_노동",
        "kr": "미국 실업률",
        "en": "US Unemployment Rate",
        "freq": "A",
        "unit": "%",
        "src": "World Bank",
        "tf": "level",
        "provider": "worldbank",
        "note": _note("연간", "World Bank SL.UEM.TOTL.ZS"),
    },
    "OECD_KR_CLI": {
        "cat": "G04_선행지수",
        "kr": "한국 OECD CLI",
        "en": "OECD CLI Korea",
        "freq": "M",
        "unit": "Index",
        "src": "OECD",
        "tf": "level",
        "provider": "oecd_cli",
        "ref_area": "KOR",
        "note": _note("월간 CLI", "100=추세. OECD SDMX DF_CLI"),
    },
    "OECD_US_CLI": {
        "cat": "G04_선행지수",
        "kr": "미국 OECD CLI",
        "en": "OECD CLI USA",
        "freq": "M",
        "unit": "Index",
        "src": "OECD",
        "tf": "level",
        "provider": "oecd_cli",
        "ref_area": "USA",
        "note": _note("월간 CLI", "100=추세. OECD SDMX DF_CLI"),
    },
    "OECD_DEU_CLI": {
        "cat": "G04_선행지수",
        "kr": "독일 OECD CLI",
        "en": "OECD CLI Germany",
        "freq": "M",
        "unit": "Index",
        "src": "OECD",
        "tf": "level",
        "provider": "oecd_cli",
        "ref_area": "DEU",
        "note": _note("월간 CLI", "유로존 대용(DEU). OECD SDMX DF_CLI"),
    },
    "IMF_KR_CURRENT_ACCOUNT": {
        "cat": "G05_대외",
        "kr": "한국 경상수지",
        "en": "Korea Current Account Balance",
        "freq": "Q",
        "unit": "B USD",
        "unit_div": 1_000_000_000,   # IMF BOP 원값은 USD 절대액 → 수집 직후 10억 달러로 통일
        "src": "IMF",
        "tf": "level",
        "provider": "imf_bop",
        "note": _note("분기, 10억 달러(B USD)", "IMF BOP CAB. KOR.NETCD_T.CAB.USD.Q"),
    },
    "ECB_EURUSD": {
        "cat": "G06_금융",
        "kr": "EUR/USD",
        "en": "EUR/USD Exchange Rate",
        "freq": "D",
        "unit": "USD/EUR",
        "src": "ECB",
        "tf": "level",
        "provider": "ecb",
        "ecb_flow": "EXR",
        "ecb_key": "D.USD.EUR.SP00.A",
        "note": _note("일간", "ECB EXR. FRED DEXUSEU와 단위 확인"),
    },
    "ECB_POLICY_RATE_MRO": {
        "cat": "G06_금융",
        "kr": "ECB MRO 금리",
        "en": "ECB Main Refinancing Rate",
        "freq": "M",
        "unit": "%",
        "src": "ECB",
        "tf": "level",
        "provider": "ecb",
        "ecb_flow": "FM",
        "ecb_key": "B.U2.EUR.4F.KR.MRR_FR.LEV",
        "note": _note("월간", "ECB FM MRR"),
    },
}

WB_MAP = {
    "WB_KR_GDP_GROWTH": ("KR", "NY.GDP.MKTP.KD.ZG"),
    "WB_US_GDP_GROWTH": ("US", "NY.GDP.MKTP.KD.ZG"),
    "WB_KR_CPI": ("KR", "FP.CPI.TOTL.ZG"),
    "WB_US_CPI": ("US", "FP.CPI.TOTL.ZG"),
    "WB_KR_UNEMP": ("KR", "SL.UEM.TOTL.ZS"),
    "WB_US_UNEMP": ("US", "SL.UEM.TOTL.ZS"),
}

# 지표별로 KR·US를 한 번에 받아 요청 수를 6 → 3으로 줄인다(부분 실패 격리).
WB_INDICATOR_COUNTRIES = {
    "NY.GDP.MKTP.KD.ZG": ("KR", "US"),
    "FP.CPI.TOTL.ZG": ("KR", "US"),
    "SL.UEM.TOTL.ZS": ("KR", "US"),
}

COMPARE_PERIODS = {
    "D": {"prev": 1, "mid": 20, "yoy": 252},
    "W": {"prev": 1, "mid": 4, "yoy": 52},
    "M": {"prev": 1, "mid": 3, "yoy": 12},
    "Q": {"prev": 1, "mid": 2, "yoy": 4},
    "A": {"prev": 1, "mid": 2, "yoy": 3},
}

OECD_CLI_URL = (
    "https://sdmx.oecd.org/public/rest/data/OECD.SDD.STES,DSD_STES@DF_CLI/.M.LI...AA...H"
)
IMF_BOP_URL = (
    "https://api.imf.org/external/sdmx/3.0/data/dataflow/IMF.STA/BOP/21.0.0/KOR.NETCD_T.CAB.USD.Q"
)
ECB_BASE = "https://data-api.ecb.europa.eu/service/data"

# ═══════════════════════════════════════════════════════════
# 3. Fetch helpers
# ═══════════════════════════════════════════════════════════

Obs = list[dict]


def fetch_worldbank_multi(countries: tuple[str, ...], indicator: str) -> dict[str, Obs]:
    """국가 여러 개를 한 번에 조회. 반환: {country: obs}."""
    url = f"https://api.worldbank.org/v2/country/{';'.join(countries)}/indicator/{indicator}"
    j = _get_json(
        url,
        params={
            "format": "json",
            "date": f"{WB_START_YEAR}:{WB_END_YEAR}",
            "per_page": 1000,
        },
    )
    if not isinstance(j, list) or len(j) < 2 or not isinstance(j[1], list):
        raise ValueError(f"unexpected World Bank payload: {str(j)[:200]}")
    out: dict[str, Obs] = {c: [] for c in countries}
    for r in j[1]:
        iso3 = r.get("countryiso3code") or (r.get("country") or {}).get("id", "")
        code = {"KOR": "KR", "USA": "US"}.get(iso3, iso3)
        if code not in out or r.get("value") is None:
            continue
        out[code].append({"date": f"{r['date']}-01-01", "value": float(r["value"])})
    for code in out:
        out[code].sort(key=lambda x: x["date"], reverse=True)
    return out


def fetch_worldbank(country: str, indicator: str) -> Obs:
    return fetch_worldbank_multi((country,), indicator).get(country, [])


def fetch_ecb(flow: str, key: str) -> Obs:
    url = f"{ECB_BASE}/{flow}/{key}"
    j = _get_json(
        url,
        headers={"Accept": "application/json"},
        params={"startPeriod": START_DATE},
    )
    structure = _sdmx_structure(j)
    time_vals = structure["dimensions"]["observation"][0]["values"]
    times = [v.get("id") or v.get("name") or v.get("value", "") for v in time_vals]
    series = j["dataSets"][0]["series"]
    first = next(iter(series.values()))
    raw = first.get("observations", {})
    obs: Obs = []
    for idx, val in raw.items():
        i = int(idx)
        if i >= len(times):
            continue
        v = val[0]
        if v is None:
            continue
        obs.append({"date": str(times[i]), "value": float(v)})
    obs.sort(key=lambda x: x["date"], reverse=True)
    return obs


def fetch_imf_bop() -> Obs:
    j = _get_json(
        IMF_BOP_URL,
        params={
            "dimensionAtObservation": "TIME_PERIOD",
            "startPeriod": START_DATE[:4],
        },
    )
    struct = _sdmx_structure(j)
    time_vals = struct["dimensions"]["observation"][0]["values"]
    times = [v.get("value") or v.get("id") for v in time_vals]
    ds = j["data"]["dataSets"][0]
    series = ds.get("series") or {}
    if not series:
        return []
    first = next(iter(series.values()))
    raw = first.get("observations", {})
    obs: Obs = []
    for idx, val in raw.items():
        i = int(idx)
        if i >= len(times):
            continue
        period = str(times[i])
        date = period if len(period) > 7 else _quarter_to_date(period)
        obs.append({"date": date, "value": float(val[0])})
    obs.sort(key=lambda x: x["date"], reverse=True)
    return obs


def apply_unit_div(obs: Obs, meta: dict) -> Obs:
    """원천 단위를 표시 단위로 한 번만 변환한다(예: IMF 경상수지 USD → B USD).

    레지스트리 `unit_div`가 없으면 원값 그대로. 이 변환을 수집 직후에 하므로
    최신값·전기비·중기비·YoY비·CSV·신호가 모두 같은 단위(B USD)로 계산된다.
    (예전에는 최신값만 fmt_val이 10억으로 나누고 전기비는 원값 USD로 찍혀
     같은 행에서 단위가 섞였다.)
    """
    div = meta.get("unit_div") or 1
    if div == 1:
        return obs
    return [{"date": o["date"], "value": round(o["value"] / div, 6)} for o in obs]


def _quarter_to_date(period: str) -> str:
    """2024-Q3 -> 2024-07-01 (quarter start)."""
    if "-Q" not in period:
        return f"{period}-01-01"
    y, q = period.split("-Q")
    month = {"1": "01", "2": "04", "3": "07", "4": "10"}.get(q, "01")
    return f"{y}-{month}-01"


def fetch_oecd_cli_bulk() -> dict[str, Obs]:
    j = _get_json(
        OECD_CLI_URL,
        params={"format": "jsondata", "lastNObservations": 120},
    )
    struct = _sdmx_structure(j)
    dims = struct["dimensions"]["series"]
    time_vals = struct["dimensions"]["observation"][0]["values"]
    times = [v.get("id") or v.get("value") or v.get("name", "") for v in time_vals]
    ds = j["data"]["dataSets"][0]
    series_raw = ds.get("series", {})
    # REF_AREA 차원의 위치를 찾아 키를 조립한다(차원 순서가 바뀌어도 동작).
    area_pos = next(
        (p for p, d in enumerate(dims) if d.get("id") == "REF_AREA"),
        0,
    )
    area_ids = [v.get("id") for v in dims[area_pos]["values"]]
    out: dict[str, Obs] = {}
    targets = {"KOR", "USA", "DEU"}
    for area in targets:
        if area not in area_ids:
            out[area] = []
            continue
        key_parts = ["0"] * len(dims)
        key_parts[area_pos] = str(area_ids.index(area))
        ser = series_raw.get(":".join(key_parts), {})
        raw = ser.get("observations", {})
        obs: Obs = []
        for oidx, val in raw.items():
            i = int(oidx)
            if i >= len(times):
                continue
            v = _obs_value(val)
            if v is None:
                continue
            period = str(times[i])
            date = f"{period}-01" if len(period) == 7 else period
            obs.append({"date": date, "value": v})
        obs.sort(key=lambda x: x["date"], reverse=True)
        out[area] = obs
    return out


def fetch_all_series() -> dict[str, Obs]:
    data: dict[str, Obs] = {}
    oecd_cache: dict[str, Obs] | None = None
    # 지표별 World Bank 캐시(예외도 저장해 같은 실패를 반복 호출하지 않는다)
    wb_cache: dict[str, dict[str, Obs] | Exception] = {}

    api_total = len(REG)
    cnt = 0
    for sid, meta in REG.items():
        cnt += 1
        provider = meta["provider"]
        print(f"  [{cnt}/{api_total}] {sid} ({meta['kr']})...", end="", flush=True)
        try:
            if provider == "worldbank":
                country, indicator = WB_MAP[sid]
                if indicator not in wb_cache:
                    try:
                        wb_cache[indicator] = fetch_worldbank_multi(
                            WB_INDICATOR_COUNTRIES.get(indicator, (country,)), indicator
                        )
                    except Exception as wb_err:  # noqa: BLE001
                        wb_cache[indicator] = wb_err
                cached = wb_cache[indicator]
                if isinstance(cached, Exception):
                    raise cached
                obs = cached.get(country, [])
            elif provider == "ecb":
                obs = fetch_ecb(meta["ecb_flow"], meta["ecb_key"])
            elif provider == "imf_bop":
                obs = fetch_imf_bop()
            elif provider == "oecd_cli":
                if oecd_cache is None:
                    oecd_cache = fetch_oecd_cli_bulk()
                    time.sleep(REQUEST_DELAY)
                obs = oecd_cache.get(meta["ref_area"], [])
            else:
                obs = []
            obs = apply_unit_div(obs, meta)
            data[sid] = obs
            print(f" OK {len(obs)}")
        except Exception as e:
            print(f" FAIL {e}")
            data[sid] = []
        time.sleep(REQUEST_DELAY)
    return data


# ═══════════════════════════════════════════════════════════
# 4. 비교·출력 (fred_fetch.py 패턴)
# ═══════════════════════════════════════════════════════════

def get_comparisons(obs: Obs, freq: str) -> dict:
    if not obs:
        return {"val": None, "date": None, "prev": None, "mid": None, "yoy": None}
    cp = COMPARE_PERIODS.get(freq, COMPARE_PERIODS["M"])

    def safe_get(idx: int):
        return obs[idx]["value"] if len(obs) > idx else None

    return {
        "val": obs[0]["value"],
        "date": obs[0]["date"],
        "prev": safe_get(cp["prev"]),
        "mid": safe_get(cp["mid"]),
        "yoy": safe_get(cp["yoy"]),
    }


def calc_change(cur, prev, tf: str):
    if cur is None or prev is None:
        return None
    if tf == "level":
        return round(cur - prev, 4)
    if tf in ("yoy_pct", "mom_pct"):
        return round((cur - prev) / abs(prev) * 100, 2) if prev != 0 else None
    if tf == "mom_diff":
        return round(cur - prev, 1)
    return None


def fmt_val(v, suffix: str = ""):
    if v is None:
        return "-"
    av = abs(v)
    if av >= 1_000_000_000:
        return f"{v/1_000_000_000:,.2f}B"
    if av >= 1_000_000:
        return f"{v/1_000_000:,.1f}M"
    if av >= 10_000:
        return f"{v:,.0f}"
    return f"{v:,.2f}{suffix}"


def fmt_chg(chg, tf="level", suffix: str = ""):
    if chg is None:
        return "-"
    if tf in ("yoy_pct", "mom_pct"):
        return f"{chg:+.2f}%"
    return f"{chg:+.2f}{suffix}"


def unit_suffix(meta: dict) -> str:
    """'B USD'처럼 단위가 둘 이상 토큰이면 첫 토큰(B)을 수치 뒤에 붙인다.

    '%', 'Index'처럼 한 토큰짜리 단위는 수치에 아무것도 붙이지 않는다.
    """
    parts = str(meta.get("unit", "")).split()
    return parts[0] if len(parts) > 1 else ""


def failed_series(all_data: dict[str, Obs], registry: dict | None = None) -> list[str]:
    """재시도 후에도 obs가 없는 시리즈 목록(정렬). 리포트에서 지우지 않고 실패로 드러낸다."""
    reg = registry or REG
    return sorted(sid for sid in reg if not all_data.get(sid))


def check_fetch_outcome(all_data: dict[str, Obs], registry: dict | None = None,
                        max_failed: int | None = None) -> tuple[int, list[str]]:
    """(exit code, 실패 SID). 허용치를 넘으면 1 — 절반만 받고 통과하는 일을 막는다."""
    budget = MAX_FAILED_SERIES if max_failed is None else max_failed
    failed = failed_series(all_data, registry)
    return (1 if len(failed) > budget else 0), failed


def generate_fact_table(all_data: dict, registry: dict | None = None) -> str:
    reg = registry or REG
    report = ["## 🌍 글로벌 거시 보조 팩트 테이블\n", f"**기준일**: {END_DATE}\n"]
    failed = failed_series(all_data, reg)
    if failed:
        report.append(f"\n> ⚠ 수집 실패 {len(failed)}/{len(reg)}: {', '.join(failed)}\n")
    categories: dict[str, list[str]] = {}
    for sid, m in reg.items():
        categories.setdefault(m["cat"], []).append(sid)
    for cat in sorted(categories):
        label = cat.split("_", 1)[1]
        report.append(f"\n### {label}\n")
        report.append("| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 중기비 | YoY비 |")
        report.append("| --- | --- | --- | --- | --- | --- | --- |")
        for sid in categories[cat]:
            m = reg[sid]
            obs = all_data.get(sid, [])
            comp = get_comparisons(obs, m["freq"])
            tf = m["tf"]
            sfx = unit_suffix(m)
            val = comp["val"]
            report.append(
                f"| {m['kr']} | {m['freq']} | {fmt_val(val, sfx)} | {comp['date'] or '-'} "
                f"| {fmt_chg(calc_change(val, comp['prev'], tf), tf, sfx)} "
                f"| {fmt_chg(calc_change(val, comp['mid'], tf), tf, sfx)} "
                f"| {fmt_chg(calc_change(val, comp['yoy'], tf), tf, sfx)} |"
            )
    return "\n".join(report)


def write_markdown(fact_table_md: str, path: Path, registry: dict | None = None) -> None:
    reg = registry or REG
    generated_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    lines = [
        "# Global Macro 보조지표 보고서\n",
        "> **데이터 성격: 글로벌 보조 (Supplementary)**",
        "> - 공식 거시경제 기준: `fred_latest.md` (FRED API)",
        "> - 본 파일: World Bank / OECD / IMF / ECB — API Key 불필요",
        "> - FRED·Market 레이어와 merge 없음. 충돌 시 **항상 FRED 우선**",
        "> - 한국 CLI는 FRED `KORLOLITOAASTSAM`과 중복 가능 — 교차 확인용\n",
        f"Generated at: {generated_at}",
        f"Data range: {START_DATE} ~ {END_DATE}",
        f"Series count: {len(reg)}\n",
        "### Included Series\n",
        "| # | Series ID | Category | Korean | English | Freq | Unit | Source |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for i, (sid, m) in enumerate(reg.items(), 1):
        cat_label = m["cat"].split("_", 1)[1]
        lines.append(
            f"| {i} | {sid} | {cat_label} | {m['kr']} | {m['en']} | {m['freq']} | {m['unit']} | {m['src']} |"
        )
    lines.extend([
        "", fact_table_md, "",
        "**비교 기간 범례**",
        "- **전기비**: D=전일, W=전주, M=전월, Q=전분기, A=전년",
        "- **중기비**: D/W=4주전, M=3개월전, Q=2분기전, A=2년전",
        "- **YoY비**: D/W/M=1년전, Q=4분기전, A=3년전\n",
        "### Instruction for Claude\n",
        "- 본 파일은 글로벌 보조 레이어입니다. 공식 분석은 fred_latest.md를 우선하세요.",
        "- IMF 경상수지 단위는 10억 달러(B USD)이며 전기비·중기비·YoY비도 같은 단위입니다.",
        "- OECD CLI는 100=추세 기준입니다.",
        "- World Bank 지표는 연간(A) 업데이트 lag가 클 수 있습니다.",
    ])
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")
    print(f"OK Markdown: {path}")


def save_csv(all_data: dict, path: Path, registry: dict | None = None) -> None:
    reg = registry or REG
    rows = []
    for sid, m in reg.items():
        obs = all_data.get(sid, [])
        comp = get_comparisons(obs, m["freq"])
        tf = m["tf"]
        val = comp["val"]
        rows.append({
            "series_id": sid,
            "category": m["cat"],
            "korean_name": m["kr"],
            "english_name": m["en"],
            "frequency": m["freq"],
            "unit": m["unit"],
            "source": m["src"],
            "transform": tf,
            "latest_date": comp["date"] or "",
            "latest_value": val if val is not None else "",
            "chg_prev": calc_change(val, comp["prev"], tf) or "",
            "chg_mid": calc_change(val, comp["mid"], tf) or "",
            "chg_yoy": calc_change(val, comp["yoy"], tf) or "",
            "note": m["note"],
        })
    df = pd.DataFrame(rows)
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False, encoding="utf-8-sig")
    print(f"OK CSV: {path} ({len(df)} rows)")


def main() -> None:
    print("=" * 60)
    print("Global Macro Layer - WB / OECD / IMF / ECB fetch")
    print(f"기간: {START_DATE} ~ {END_DATE}")
    print("=" * 60)

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    HISTORY_DIR.mkdir(parents=True, exist_ok=True)

    print("\n[1/3] Global API 데이터 조회...")
    all_data = fetch_all_series()

    api_total = len(REG)
    code, failed = check_fetch_outcome(all_data)
    success = api_total - len(failed)
    print(f"\n  -> success: {success}/{api_total} ({success / api_total:.0%})")
    if failed:
        print(f"::warning::수집 실패 {len(failed)}/{api_total}: {', '.join(failed)}")
    if code:
        print(f"ERROR 수집 실패 {len(failed)}건 > 허용 {MAX_FAILED_SERIES}건 -> abort (파일 미갱신)")
        sys.exit(code)

    # 실패 시리즈도 레지스트리에 남겨 '-'와 ⚠ 수집 실패 줄로 드러낸다(조용히 삭제하지 않음).
    print("\n[2/3] 팩트 테이블 생성...")
    fact_md = generate_fact_table(all_data, REG)
    write_markdown(fact_md, DATA_DIR / "global_latest.md", REG)

    print("\n[3/3] CSV 저장...")
    save_csv(all_data, DATA_DIR / "global_latest.csv", REG)
    ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    save_csv(all_data, HISTORY_DIR / f"global_{ts}.csv", REG)

    print("\n" + "=" * 60)
    print("Done")
    print("=" * 60)


if __name__ == "__main__":
    main()
