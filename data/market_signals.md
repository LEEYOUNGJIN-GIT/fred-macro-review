# Market 보조 신호 대시보드

> **보조지표 신호 — fred_signals.md / fred_regime.md의 보완**
> - 공식 매크로 신호 18개·2x2 레짐: FRED 레이어만 사용
> - Ratio 신호: 무차원, 전기/YoY 방향만 해석 (절대값 기준 없음)
> - market_fetch 실패 시 본 파일 갱신 없음
> Data as-of: 2026-12-08 (oldest: 2026-12-07 ^NDX)
> Freshness: OK (oldest 1d ≤ 5d)
> Generated: 2026-12-08 06:57:18 UTC

## 신호 요약

| # | 신호 | 상태 | 값 | 핵심 요약 |
|---|------|------|-----|----------|
| 1 | 한국 주식 | 🔵 중립 | 8.8400 | KOSPI YoY=+34.53%, KOSDAQ YoY=-16.85%, KOSPI 4W=+1.70% |
| 2 | Breadth | 🔵 균형 | 0.3020 | RSP/SPY=0.3020 (Ratio, 무차원), 4W Δ=+0.0082, 4W 상승=breadth 개선 |
| 3 | Risk-on/off | 🔵 중립 | 1.6395 | SPHB/SPLV=1.6395 (Ratio, 무차원), 4W Δ=-0.0350 |
| 4 | VIX Term | 🟢 contango | 0.9105 | VIX3M=23.80, VIX/VIX3M=0.9105 (FRED VIXCLS/^VIX3M), VIX3M 4W Δ=-0.80 |
| 5 | 섹터 로테이션 | 🟠 경계 | -5.9700 | XLK 4W=-4.56%, XLE 4W=+1.41%, XLK-XLE=-5.97%p, XLP 4W=+2.63%, 방어(XLP) > 기술 → risk-off 로테이션 |
| 6 | 신용 방향 | 🔵 중립 | 0.7379 | HYG/LQD=0.7379 (Ratio, OAS 아님), 4W Δ=-0.0009 |

## 신호 상세

### 🔵 한국 주식 — 중립
- **값**: 8.84
- **상세**: KOSPI YoY=+34.53%, KOSDAQ YoY=-16.85%, KOSPI 4W=+1.70%
- **시리즈**: ^KS11, ^KQ11

### 🔵 Breadth — 균형
- **값**: 0.301994
- **상세**: RSP/SPY=0.3020 (Ratio, 무차원), 4W Δ=+0.0082, 4W 상승=breadth 개선
- **시리즈**: MARKET_BREADTH, RSP, SPY

### 🔵 Risk-on/off — 중립
- **값**: 1.639547
- **상세**: SPHB/SPLV=1.6395 (Ratio, 무차원), 4W Δ=-0.0350
- **시리즈**: MARKET_RISK_ON, SPHB, SPLV

### 🟢 VIX Term — contango
- **값**: 0.9105
- **상세**: VIX3M=23.80, VIX/VIX3M=0.9105 (FRED VIXCLS/^VIX3M), VIX3M 4W Δ=-0.80
- **시리즈**: ^VIX3M, VIXCLS

### 🟠 섹터 로테이션 — 경계
- **값**: -5.97
- **상세**: XLK 4W=-4.56%, XLE 4W=+1.41%, XLK-XLE=-5.97%p, XLP 4W=+2.63%, 방어(XLP) > 기술 → risk-off 로테이션
- **시리즈**: XLK, XLE, XLP

### 🔵 신용 방향 — 중립
- **값**: 0.737913
- **상세**: HYG/LQD=0.7379 (Ratio, OAS 아님), 4W Δ=-0.0009
- **시리즈**: HYG_LQD_RATIO, HYG, LQD

---
*Market Layer v1 — 보조 신호 6개. 공식 거시: fred_signals.md*