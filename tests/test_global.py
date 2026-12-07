#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tests/test_global.py - global_fetch.py / Global_signals.py 검증
(pytest 없이도 `python tests/test_global.py`로 실행된다)

이 테스트가 지키는 것
  [단위]  IMF 경상수지 원값(USD 절대액)이 수집 단계에서 B USD(10억 달러) 한 단위로 변환되고,
          최신값·전기비·중기비·YoY비·CSV가 모두 같은 단위로 표시된다
          (예전에는 최신값만 116.63B, 전기비는 +42249900000.00으로 섞였다)
  [신호]  Global_signals가 변환된 값을 다시 1e9로 나누지 않는다(이중 스케일 방지)
모든 데이터는 합성이라 네트워크가 필요 없다.
"""
from __future__ import annotations

import csv
import sys
import tempfile
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import pandas as pd          # noqa: E402

import global_fetch as G     # noqa: E402
import Global_signals as GS  # noqa: E402

SID = "IMF_KR_CURRENT_ACCOUNT"

# IMF BOP API가 실제로 주는 원값(USD 절대액, 최신순)
RAW_IMF = [
    {"date": "2026-04-01", "value": 116_630_100_000.0},
    {"date": "2026-01-01", "value": 74_380_200_000.0},
    {"date": "2025-10-01", "value": 39_168_200_000.0},
    {"date": "2025-07-01", "value": 28_385_800_000.0},
    {"date": "2025-04-01", "value": 19_486_400_000.0},
]


def _converted():
    return G.apply_unit_div(RAW_IMF, G.REG[SID])


def test_imf_raw_usd_converted_to_b_usd():
    conv = _converted()
    assert conv[0]["value"] == 116.6301, conv[0]
    assert G.get_comparisons(conv, "Q")["prev"] == 74.3802


def test_imf_fact_table_shows_one_unit_per_row():
    conv = _converted()
    md = G.generate_fact_table({SID: conv}, {SID: G.REG[SID]})
    assert "| 한국 경상수지 | Q | 116.63B | 2026-04-01 | +42.25B | +77.46B | +97.14B |" in md, md
    # 예전 결함: 전기비가 원값 USD로 찍혀 같은 행에서 단위가 섞였다
    assert "42249900000" not in md
    assert "+42.25B" in md


def test_imf_csv_and_unit_column_agree():
    conv = _converted()
    out = Path(tempfile.mkdtemp()) / "global_latest.csv"
    G.save_csv({SID: conv}, out, {SID: G.REG[SID]})
    row = next(csv.DictReader(out.open(encoding="utf-8-sig")))
    assert row["unit"] == "B USD", row["unit"]
    assert float(row["latest_value"]) == 116.6301
    assert float(row["chg_prev"]) == 42.2499
    assert float(row["chg_yoy"]) == 97.1437


def test_series_without_unit_div_is_untouched():
    obs = [{"date": "2026-10-01", "value": 101.9779}]
    assert G.apply_unit_div(obs, G.REG["OECD_KR_CLI"]) == obs
    assert G.unit_suffix(G.REG["OECD_KR_CLI"]) == ""
    assert G.unit_suffix(G.REG[SID]) == "B"
    assert G.fmt_chg(-0.2447, "level", "") == "-0.24"


def test_signal_external_balance_reads_b_usd_without_double_scaling():
    df = pd.DataFrame([
        {"series_id": SID, "latest_value": 116.6301, "chg_prev": 42.2499,
         "chg_mid": 77.4619, "chg_yoy": 88.2443},
    ]).set_index("series_id")
    sig = GS.calc_external_balance(df)
    assert "경상수지=116.6B USD" in sig["detail"], sig
    assert "전분기 Δ=+42.2B" in sig["detail"], sig
    assert sig["value"] == 116.6301
    assert sig["status"] == "흑자"


def _all_fetched() -> dict:
    return {sid: [{"date": "2026-10-01", "value": 100.0}] for sid in G.REG}


def test_half_of_series_no_longer_passes():
    data = _all_fetched()
    for sid in list(G.REG)[: len(G.REG) // 2]:      # 12개 중 6개 실패 = 예전엔 50%로 통과
        data[sid] = []
    code, failed = G.check_fetch_outcome(data)
    assert code == 1
    assert len(failed) == len(G.REG) // 2


def test_all_fetched_passes():
    assert G.check_fetch_outcome(_all_fetched()) == (0, [])


def test_small_outage_passes_but_is_reported():
    data = _all_fetched()
    ecb = ["ECB_EURUSD", "ECB_POLICY_RATE_MRO"]
    for sid in ecb:
        data[sid] = []
    assert G.check_fetch_outcome(data) == (0, ecb)               # 허용 예산 2 이내


def test_over_budget_fails():
    data = _all_fetched()
    for sid in list(G.REG)[:3]:
        data[sid] = []
    assert G.check_fetch_outcome(data)[0] == 1                   # 3건은 예산 초과


def test_failed_series_stays_in_report_with_warning():
    data = {SID: _converted()}
    md = G.generate_fact_table(data, G.REG)          # 나머지 11개는 빈 리스트
    assert "⚠ 수집 실패 11/12" in md, md
    assert "| 한국 경상수지 | Q | 116.63B" in md      # 행은 지워지지 않는다
    assert "| 미국 실질 GDP 성장률 | A | - | - |" in md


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
