# Market 보조 신호 대시보드

> **보조지표 신호 — fred_signals.md / fred_regime.md의 보완**
> - 공식 매크로 신호 18개·2x2 레짐: FRED 레이어만 사용
> - Ratio 신호: 무차원, 전기/YoY 방향만 해석 (절대값 기준 없음)
> - market_fetch 실패 시 본 파일 갱신 없음
> Data as-of: 2026-12-04 (oldest: 2026-12-04 ^KS11)
> Freshness: OK (oldest 1d ≤ 5d)
> Generated: 2026-12-05 02:43:58 UTC

## 신호 요약

| # | 신호 | 상태 | 값 | 핵심 요약 |
|---|------|------|-----|----------|
| 1 | 한국 주식 | 🔵 중립 | 9.6700 | KOSPI YoY=+36.28%, KOSDAQ YoY=-16.94%, KOSPI 4W=+3.59% |
| 2 | Breadth | 🔵 균형 | 0.3019 | RSP/SPY=0.3019 (Ratio, 무차원), 4W Δ=+0.0060, 4W 상승=breadth 개선 |
| 3 | Risk-on/off | 🔵 중립 | 1.6842 | SPHB/SPLV=1.6842 (Ratio, 무차원), 4W Δ=+0.0683 |
| 4 | VIX Term | 🟢 contango | 0.8190 | VIX3M=22.54, VIX/VIX3M=0.8190 (FRED VIXCLS/^VIX3M), VIX3M 4W Δ=-3.01 |
| 5 | 섹터 로테이션 | 🟠 경계 | -3.0500 | XLK 4W=-0.97%, XLE 4W=+2.08%, XLK-XLE=-3.05%p, XLP 4W=+1.50%, 방어(XLP) > 기술 → risk-off 로테이션 |
| 6 | 신용 방향 | 🔵 중립 | 0.7395 | HYG/LQD=0.7395 (Ratio, OAS 아님), 4W Δ=+0.0011 |

## 신호 상세

### 🔵 한국 주식 — 중립
- **값**: 9.67
- **상세**: KOSPI YoY=+36.28%, KOSDAQ YoY=-16.94%, KOSPI 4W=+3.59%
- **시리즈**: ^KS11, ^KQ11

### 🔵 Breadth — 균형
- **값**: 0.301862
- **상세**: RSP/SPY=0.3019 (Ratio, 무차원), 4W Δ=+0.0060, 4W 상승=breadth 개선
- **시리즈**: MARKET_BREADTH, RSP, SPY

### 🔵 Risk-on/off — 중립
- **값**: 1.684204
- **상세**: SPHB/SPLV=1.6842 (Ratio, 무차원), 4W Δ=+0.0683
- **시리즈**: MARKET_RISK_ON, SPHB, SPLV

### 🟢 VIX Term — contango
- **값**: 0.819
- **상세**: VIX3M=22.54, VIX/VIX3M=0.8190 (FRED VIXCLS/^VIX3M), VIX3M 4W Δ=-3.01
- **시리즈**: ^VIX3M, VIXCLS

### 🟠 섹터 로테이션 — 경계
- **값**: -3.05
- **상세**: XLK 4W=-0.97%, XLE 4W=+2.08%, XLK-XLE=-3.05%p, XLP 4W=+1.50%, 방어(XLP) > 기술 → risk-off 로테이션
- **시리즈**: XLK, XLE, XLP

### 🔵 신용 방향 — 중립
- **값**: 0.739539
- **상세**: HYG/LQD=0.7395 (Ratio, OAS 아님), 4W Δ=+0.0011
- **시리즈**: HYG_LQD_RATIO, HYG, LQD

---
*Market Layer v1 — 보조 신호 6개. 공식 거시: fred_signals.md*