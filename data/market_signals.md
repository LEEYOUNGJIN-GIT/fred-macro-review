# Market 보조 신호 대시보드

> **보조지표 신호 — fred_signals.md / fred_regime.md의 보완**
> - 공식 매크로 신호 18개·2x2 레짐: FRED 레이어만 사용
> - Ratio 신호: 무차원, 전기/YoY 방향만 해석 (절대값 기준 없음)
> - market_fetch 실패 시 본 파일 갱신 없음
> Data as-of: 2026-12-29 (oldest: 2026-12-28 ^NDX)
> Freshness: OK (oldest 1d ≤ 5d)
> Generated: 2026-12-29 03:22:52 UTC

## 신호 요약

| # | 신호 | 상태 | 값 | 핵심 요약 |
|---|------|------|-----|----------|
| 1 | 한국 주식 | 🔵 중립 | 6.2500 | KOSPI YoY=+30.54%, KOSDAQ YoY=-18.04%, KOSPI 4W=-0.02% |
| 2 | Breadth | 🔵 중립 | 0.2948 | RSP/SPY=0.2948 (Ratio, 무차원), 4W Δ=-0.0049 |
| 3 | Risk-on/off | 🟢 risk-on | 1.7805 | SPHB/SPLV=1.7805 (Ratio, 무차원), 4W Δ=+0.1691 |
| 4 | VIX Term | 🟢 contango | 0.8121 | VIX3M=18.25, VIX/VIX3M=0.8121 (FRED VIXCLS/^VIX3M), VIX3M 4W Δ=-5.57 |
| 5 | 섹터 로테이션 | 🔵 중립 | 2.9500 | XLK 4W=+4.65%, XLE 4W=+1.70%, XLK-XLE=+2.95%p, XLP 4W=-2.69% |
| 6 | 신용 방향 | 🟢 완화 | 0.7413 | HYG/LQD=0.7413 (Ratio, OAS 아님), 4W Δ=+0.0061 |

## 신호 상세

### 🔵 한국 주식 — 중립
- **값**: 6.25
- **상세**: KOSPI YoY=+30.54%, KOSDAQ YoY=-18.04%, KOSPI 4W=-0.02%
- **시리즈**: ^KS11, ^KQ11

### 🔵 Breadth — 중립
- **값**: 0.294782
- **상세**: RSP/SPY=0.2948 (Ratio, 무차원), 4W Δ=-0.0049
- **시리즈**: MARKET_BREADTH, RSP, SPY

### 🟢 Risk-on/off — risk-on
- **값**: 1.780472
- **상세**: SPHB/SPLV=1.7805 (Ratio, 무차원), 4W Δ=+0.1691
- **시리즈**: MARKET_RISK_ON, SPHB, SPLV

### 🟢 VIX Term — contango
- **값**: 0.8121
- **상세**: VIX3M=18.25, VIX/VIX3M=0.8121 (FRED VIXCLS/^VIX3M), VIX3M 4W Δ=-5.57
- **시리즈**: ^VIX3M, VIXCLS

### 🔵 섹터 로테이션 — 중립
- **값**: 2.95
- **상세**: XLK 4W=+4.65%, XLE 4W=+1.70%, XLK-XLE=+2.95%p, XLP 4W=-2.69%
- **시리즈**: XLK, XLE, XLP

### 🟢 신용 방향 — 완화
- **값**: 0.741255
- **상세**: HYG/LQD=0.7413 (Ratio, OAS 아님), 4W Δ=+0.0061
- **시리즈**: HYG_LQD_RATIO, HYG, LQD

---
*Market Layer v1 — 보조 신호 6개. 공식 거시: fred_signals.md*