#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tests/test_fred.py - fred_fetch.py 수집 통과 기준 검증
(pytest 없이도 `python tests/test_fred.py`로 실행된다)

이 테스트가 지키는 것
  [기준]  성공률 50%만 넘으면 통과하던 기준을 없앴다. 실패가 허용치(기본 0)를 넘으면
          exit 1(파일 미갱신)이고, 99개 중 50개만 받은 경우도 실패로 처리된다
  [표시]  실패 시리즈를 리포트에서 지우지 않고 ⚠ 수집 실패 줄과 N/A 행으로 남긴다
모든 데이터는 합성이라 네트워크가 필요 없다.
"""
from __future__ import annotations

import os
import sys
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

os.environ.setdefault("FRED_API_KEY", "test-key")   # import 시 키 검사 통과용
import fred_fetch as F  # noqa: E402

API_SIDS = [sid for sid, m in F.REG.items() if m["tf"] != "calculated"]


def _full_data():
    return {sid: [{"date": "2026-12-03", "value": 1.0}] for sid in API_SIDS}


def test_half_success_no_longer_passes():
    data = _full_data()
    for sid in API_SIDS[: len(API_SIDS) // 2]:      # 절반을 실패로 만든다
        data[sid] = []
    code, failed = F.check_fetch_outcome(data)
    assert code == 1, (code, len(failed))
    assert len(failed) == len(API_SIDS) // 2


def test_all_fetched_passes():
    assert F.check_fetch_outcome(_full_data()) == (0, [])


def test_small_outage_passes_but_is_reported():
    data = _full_data()
    data[API_SIDS[0]] = []
    assert F.check_fetch_outcome(data) == (0, [API_SIDS[0]])      # 허용 예산 2 이내
    data[API_SIDS[1]] = []
    assert F.check_fetch_outcome(data) == (0, sorted(API_SIDS[:2]))


def test_over_budget_fails():
    data = _full_data()
    for sid in API_SIDS[:3]:
        data[sid] = []                                            # 예산 3건 초과
    code, failed = F.check_fetch_outcome(data)
    assert code == 1 and len(failed) == 3
    assert F.check_fetch_outcome(data, max_failed=0)[0] == 1       # 엄격 모드도 가능


def test_calculated_series_are_not_counted_as_failures():
    calc = [sid for sid, m in F.REG.items() if m["tf"] == "calculated"]
    assert calc                                        # 파생지표가 실제로 있다
    data = _full_data()
    for sid in calc:
        data[sid] = []                                 # 파생지표는 수집 대상이 아니다
    assert F.failed_series(data) == []
    assert F.check_fetch_outcome(data)[0] == 0


def test_failed_series_kept_in_report_with_warning():
    data = _full_data()
    missing = API_SIDS[0]
    data[missing] = []
    md = F.generate_fact_table(data)
    assert f"⚠ 수집 실패 1/{len(API_SIDS)}: {missing}" in md
    assert f"| {F.REG[missing]['kr']} " in md        # 행 자체는 남아 있다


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
