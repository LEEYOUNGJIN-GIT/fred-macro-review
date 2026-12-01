# Market 보조 신호 대시보드

> **보조지표 신호 — fred_signals.md / fred_regime.md의 보완**
> - 공식 매크로 신호 18개·2x2 레짐: FRED 레이어만 사용
> - Ratio 신호: 무차원, 전기/YoY 방향만 해석 (절대값 기준 없음)
> - market_fetch 실패 시 본 파일 갱신 없음
> Data as-of: 2026-12-01 (oldest: 2026-11-30 ^NDX)
> Freshness: OK (oldest 1d ≤ 5d)
> Generated: 2026-12-01 09:40:38 UTC

## 신호 요약

| # | 신호 | 상태 | 값 | 핵심 요약 |
|---|------|------|-----|----------|
| 1 | 한국 주식 | 🔵 중립 | 9.2300 | KOSPI YoY=+34.48%, KOSDAQ YoY=-16.02%, KOSPI 4W=-6.45% |
| 2 | Breadth | 🔵 중립 | 0.2970 | RSP/SPY=0.2970 (Ratio, 무차원), 4W Δ=+0.0082, 4W 상승=breadth 개선 |
| 3 | Risk-on/off | 🔵 중립 | 1.6705 | SPHB/SPLV=1.6705 (Ratio, 무차원), 4W Δ=-0.1288 |
| 4 | VIX Term | 🟡 backwardation | 1.0521 | VIX3M=22.63, VIX/VIX3M=1.0521 (FRED VIXCLS/^VIX3M), VIX3M 4W Δ=+1.85 |
| 5 | 섹터 로테이션 | 🔵 중립 | 1.3000 | XLK 4W=-9.84%, XLE 4W=-11.14%, XLK-XLE=+1.30%p, XLP 4W=+2.00%, 방어(XLP) > 기술 → risk-off 로테이션 |
| 6 | 신용 방향 | 🔵 중립 | 0.7369 | HYG/LQD=0.7369 (Ratio, OAS 아님), 4W Δ=-0.0046 |

## 신호 상세

### 🔵 한국 주식 — 중립
- **값**: 9.23
- **상세**: KOSPI YoY=+34.48%, KOSDAQ YoY=-16.02%, KOSPI 4W=-6.45%
- **시리즈**: ^KS11, ^KQ11

### 🔵 Breadth — 중립
- **값**: 0.297031
- **상세**: RSP/SPY=0.2970 (Ratio, 무차원), 4W Δ=+0.0082, 4W 상승=breadth 개선
- **시리즈**: MARKET_BREADTH, RSP, SPY

### 🔵 Risk-on/off — 중립
- **값**: 1.670531
- **상세**: SPHB/SPLV=1.6705 (Ratio, 무차원), 4W Δ=-0.1288
- **시리즈**: MARKET_RISK_ON, SPHB, SPLV

### 🟡 VIX Term — backwardation
- **값**: 1.0521
- **상세**: VIX3M=22.63, VIX/VIX3M=1.0521 (FRED VIXCLS/^VIX3M), VIX3M 4W Δ=+1.85
- **시리즈**: ^VIX3M, VIXCLS

### 🔵 섹터 로테이션 — 중립
- **값**: 1.3
- **상세**: XLK 4W=-9.84%, XLE 4W=-11.14%, XLK-XLE=+1.30%p, XLP 4W=+2.00%, 방어(XLP) > 기술 → risk-off 로테이션
- **시리즈**: XLK, XLE, XLP

### 🔵 신용 방향 — 중립
- **값**: 0.736943
- **상세**: HYG/LQD=0.7369 (Ratio, OAS 아님), 4W Δ=-0.0046
- **시리즈**: HYG_LQD_RATIO, HYG, LQD

---
*Market Layer v1 — 보조 신호 6개. 공식 거시: fred_signals.md*