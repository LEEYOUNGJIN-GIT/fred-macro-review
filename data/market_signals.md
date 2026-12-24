# Market 보조 신호 대시보드

> **보조지표 신호 — fred_signals.md / fred_regime.md의 보완**
> - 공식 매크로 신호 18개·2x2 레짐: FRED 레이어만 사용
> - Ratio 신호: 무차원, 전기/YoY 방향만 해석 (절대값 기준 없음)
> - market_fetch 실패 시 본 파일 갱신 없음
> Data as-of: 2026-12-24 (oldest: 2026-12-22 RSP)
> Freshness: OK (oldest 2d ≤ 5d)
> Generated: 2026-12-24 01:02:57 UTC

## 신호 요약

| # | 신호 | 상태 | 값 | 핵심 요약 |
|---|------|------|-----|----------|
| 1 | 한국 주식 | 🟡 둔화 | 3.7300 | KOSPI YoY=+28.06%, KOSDAQ YoY=-20.60%, KOSPI 4W=+12.06% |
| 2 | Breadth | 🔵 중립 | 0.2944 | RSP/SPY=0.2944 (Ratio, 무차원), 4W Δ=-0.0001 |
| 3 | Risk-on/off | 🟢 risk-on | 1.7896 | SPHB/SPLV=1.7896 (Ratio, 무차원), 4W Δ=+0.1311 |
| 4 | VIX Term | 🟢 contango | 0.9055 | VIX3M=19.16, VIX/VIX3M=0.9055 (FRED VIXCLS/^VIX3M), VIX3M 4W Δ=-6.31 |
| 5 | 섹터 로테이션 | 🟡 둔화 | -1.7100 | XLK 4W=+1.61%, XLE 4W=+3.32%, XLK-XLE=-1.71%p, XLP 4W=-1.69% |
| 6 | 신용 방향 | 🔵 중립 | 0.7396 | HYG/LQD=0.7396 (Ratio, OAS 아님), 4W Δ=+0.0048 |

## 신호 상세

### 🟡 한국 주식 — 둔화
- **값**: 3.73
- **상세**: KOSPI YoY=+28.06%, KOSDAQ YoY=-20.60%, KOSPI 4W=+12.06%
- **시리즈**: ^KS11, ^KQ11

### 🔵 Breadth — 중립
- **값**: 0.294387
- **상세**: RSP/SPY=0.2944 (Ratio, 무차원), 4W Δ=-0.0001
- **시리즈**: MARKET_BREADTH, RSP, SPY

### 🟢 Risk-on/off — risk-on
- **값**: 1.789642
- **상세**: SPHB/SPLV=1.7896 (Ratio, 무차원), 4W Δ=+0.1311
- **시리즈**: MARKET_RISK_ON, SPHB, SPLV

### 🟢 VIX Term — contango
- **값**: 0.9055
- **상세**: VIX3M=19.16, VIX/VIX3M=0.9055 (FRED VIXCLS/^VIX3M), VIX3M 4W Δ=-6.31
- **시리즈**: ^VIX3M, VIXCLS

### 🟡 섹터 로테이션 — 둔화
- **값**: -1.71
- **상세**: XLK 4W=+1.61%, XLE 4W=+3.32%, XLK-XLE=-1.71%p, XLP 4W=-1.69%
- **시리즈**: XLK, XLE, XLP

### 🔵 신용 방향 — 중립
- **값**: 0.739604
- **상세**: HYG/LQD=0.7396 (Ratio, OAS 아님), 4W Δ=+0.0048
- **시리즈**: HYG_LQD_RATIO, HYG, LQD

---
*Market Layer v1 — 보조 신호 6개. 공식 거시: fred_signals.md*