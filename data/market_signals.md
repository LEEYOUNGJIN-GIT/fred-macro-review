# Market 보조 신호 대시보드

> **보조지표 신호 — fred_signals.md / fred_regime.md의 보완**
> - 공식 매크로 신호 18개·2x2 레짐: FRED 레이어만 사용
> - Ratio 신호: 무차원, 전기/YoY 방향만 해석 (절대값 기준 없음)
> - market_fetch 실패 시 본 파일 갱신 없음
> Data as-of: 2026-12-22 (oldest: 2026-12-21 ^NDX)
> Freshness: OK (oldest 1d ≤ 5d)
> Generated: 2026-12-22 02:30:09 UTC

## 신호 요약

| # | 신호 | 상태 | 값 | 핵심 요약 |
|---|------|------|-----|----------|
| 1 | 한국 주식 | 🟡 둔화 | 3.1200 | KOSPI YoY=+25.99%, KOSDAQ YoY=-19.74%, KOSPI 4W=+4.07% |
| 2 | Breadth | 🔵 중립 | 0.2936 | RSP/SPY=0.2936 (Ratio, 무차원), 4W Δ=-0.0069, 4W 하락=대형주 쏠림 |
| 3 | Risk-on/off | 🟢 risk-on | 1.8528 | SPHB/SPLV=1.8528 (Ratio, 무차원), 4W Δ=+0.3227 |
| 4 | VIX Term | 🟢 contango | 0.8743 | VIX3M=19.89, VIX/VIX3M=0.8743 (FRED VIXCLS/^VIX3M), VIX3M 4W Δ=-11.05 |
| 5 | 섹터 로테이션 | 🟢 확장 | 12.5800 | XLK 4W=+13.31%, XLE 4W=+0.73%, XLK-XLE=+12.58%p, XLP 4W=-2.56% |
| 6 | 신용 방향 | 🔵 중립 | 0.7396 | HYG/LQD=0.7396 (Ratio, OAS 아님), 4W Δ=+0.0050 |

## 신호 상세

### 🟡 한국 주식 — 둔화
- **값**: 3.12
- **상세**: KOSPI YoY=+25.99%, KOSDAQ YoY=-19.74%, KOSPI 4W=+4.07%
- **시리즈**: ^KS11, ^KQ11

### 🔵 Breadth — 중립
- **값**: 0.293638
- **상세**: RSP/SPY=0.2936 (Ratio, 무차원), 4W Δ=-0.0069, 4W 하락=대형주 쏠림
- **시리즈**: MARKET_BREADTH, RSP, SPY

### 🟢 Risk-on/off — risk-on
- **값**: 1.852775
- **상세**: SPHB/SPLV=1.8528 (Ratio, 무차원), 4W Δ=+0.3227
- **시리즈**: MARKET_RISK_ON, SPHB, SPLV

### 🟢 VIX Term — contango
- **값**: 0.8743
- **상세**: VIX3M=19.89, VIX/VIX3M=0.8743 (FRED VIXCLS/^VIX3M), VIX3M 4W Δ=-11.05
- **시리즈**: ^VIX3M, VIXCLS

### 🟢 섹터 로테이션 — 확장
- **값**: 12.58
- **상세**: XLK 4W=+13.31%, XLE 4W=+0.73%, XLK-XLE=+12.58%p, XLP 4W=-2.56%
- **시리즈**: XLK, XLE, XLP

### 🔵 신용 방향 — 중립
- **값**: 0.739633
- **상세**: HYG/LQD=0.7396 (Ratio, OAS 아님), 4W Δ=+0.0050
- **시리즈**: HYG_LQD_RATIO, HYG, LQD

---
*Market Layer v1 — 보조 신호 6개. 공식 거시: fred_signals.md*