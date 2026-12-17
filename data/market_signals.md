# Market 보조 신호 대시보드

> **보조지표 신호 — fred_signals.md / fred_regime.md의 보완**
> - 공식 매크로 신호 18개·2x2 레짐: FRED 레이어만 사용
> - Ratio 신호: 무차원, 전기/YoY 방향만 해석 (절대값 기준 없음)
> - market_fetch 실패 시 본 파일 갱신 없음
> Data as-of: 2026-12-17 (oldest: 2026-12-15 RSP)
> Freshness: OK (oldest 2d ≤ 5d)
> Generated: 2026-12-17 01:39:59 UTC

## 신호 요약

| # | 신호 | 상태 | 값 | 핵심 요약 |
|---|------|------|-----|----------|
| 1 | 한국 주식 | 🟡 둔화 | 3.0000 | KOSPI YoY=+26.82%, KOSDAQ YoY=-20.82%, KOSPI 4W=+0.82% |
| 2 | Breadth | 🔵 균형 | 0.3013 | RSP/SPY=0.3013 (Ratio, 무차원), 4W Δ=+0.0054, 4W 상승=breadth 개선 |
| 3 | Risk-on/off | 🔵 중립 | 1.6811 | SPHB/SPLV=1.6811 (Ratio, 무차원), 4W Δ=+0.0363 |
| 4 | VIX Term | 🔵 중립 | 1.0363 | VIX3M=24.51, VIX/VIX3M=1.0363 (FRED VIXCLS/^VIX3M), VIX3M 4W Δ=-0.47 |
| 5 | 섹터 로테이션 | 🔵 중립 | 2.8300 | XLK 4W=-7.74%, XLE 4W=-10.57%, XLK-XLE=+2.83%p, XLP 4W=-5.08%, 방어(XLP) > 기술 → risk-off 로테이션 |
| 6 | 신용 방향 | 🟠 긴축 | 0.7309 | HYG/LQD=0.7309 (Ratio, OAS 아님), 4W Δ=-0.0148 |

## 신호 상세

### 🟡 한국 주식 — 둔화
- **값**: 3.0
- **상세**: KOSPI YoY=+26.82%, KOSDAQ YoY=-20.82%, KOSPI 4W=+0.82%
- **시리즈**: ^KS11, ^KQ11

### 🔵 Breadth — 균형
- **값**: 0.301262
- **상세**: RSP/SPY=0.3013 (Ratio, 무차원), 4W Δ=+0.0054, 4W 상승=breadth 개선
- **시리즈**: MARKET_BREADTH, RSP, SPY

### 🔵 Risk-on/off — 중립
- **값**: 1.681144
- **상세**: SPHB/SPLV=1.6811 (Ratio, 무차원), 4W Δ=+0.0363
- **시리즈**: MARKET_RISK_ON, SPHB, SPLV

### 🔵 VIX Term — 중립
- **값**: 1.0363
- **상세**: VIX3M=24.51, VIX/VIX3M=1.0363 (FRED VIXCLS/^VIX3M), VIX3M 4W Δ=-0.47
- **시리즈**: ^VIX3M, VIXCLS

### 🔵 섹터 로테이션 — 중립
- **값**: 2.83
- **상세**: XLK 4W=-7.74%, XLE 4W=-10.57%, XLK-XLE=+2.83%p, XLP 4W=-5.08%, 방어(XLP) > 기술 → risk-off 로테이션
- **시리즈**: XLK, XLE, XLP

### 🟠 신용 방향 — 긴축
- **값**: 0.73095
- **상세**: HYG/LQD=0.7309 (Ratio, OAS 아님), 4W Δ=-0.0148
- **시리즈**: HYG_LQD_RATIO, HYG, LQD

---
*Market Layer v1 — 보조 신호 6개. 공식 거시: fred_signals.md*