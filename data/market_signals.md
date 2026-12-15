# Market 보조 신호 대시보드

> **보조지표 신호 — fred_signals.md / fred_regime.md의 보완**
> - 공식 매크로 신호 18개·2x2 레짐: FRED 레이어만 사용
> - Ratio 신호: 무차원, 전기/YoY 방향만 해석 (절대값 기준 없음)
> - market_fetch 실패 시 본 파일 갱신 없음
> Data as-of: 2026-12-15 (oldest: 2026-12-14 ^KS11)
> Freshness: OK (oldest 1d ≤ 5d)
> Generated: 2026-12-15 15:11:50 UTC

## 신호 요약

| # | 신호 | 상태 | 값 | 핵심 요약 |
|---|------|------|-----|----------|
| 1 | 한국 주식 | 🟡 둔화 | 3.7600 | KOSPI YoY=+28.44%, KOSDAQ YoY=-20.92%, KOSPI 4W=+0.60% |
| 2 | Breadth | 🔵 균형 | 0.3010 | RSP/SPY=0.3010 (Ratio, 무차원), 4W Δ=+0.0051, 4W 상승=breadth 개선 |
| 3 | Risk-on/off | 🔵 중립 | 1.6818 | SPHB/SPLV=1.6818 (Ratio, 무차원), 4W Δ=+0.0370 |
| 4 | VIX Term | 🟢 contango | 0.9259 | VIX3M=25.11, VIX/VIX3M=0.9259 (FRED VIXCLS/^VIX3M), VIX3M 4W Δ=+2.09 |
| 5 | 섹터 로테이션 | 🔵 중립 | 1.9000 | XLK 4W=-7.02%, XLE 4W=-8.92%, XLK-XLE=+1.90%p, XLP 4W=-4.00%, 방어(XLP) > 기술 → risk-off 로테이션 |
| 6 | 신용 방향 | 🟠 긴축 | 0.7319 | HYG/LQD=0.7319 (Ratio, OAS 아님), 4W Δ=-0.0138 |

## 신호 상세

### 🟡 한국 주식 — 둔화
- **값**: 3.76
- **상세**: KOSPI YoY=+28.44%, KOSDAQ YoY=-20.92%, KOSPI 4W=+0.60%
- **시리즈**: ^KS11, ^KQ11

### 🔵 Breadth — 균형
- **값**: 0.300963
- **상세**: RSP/SPY=0.3010 (Ratio, 무차원), 4W Δ=+0.0051, 4W 상승=breadth 개선
- **시리즈**: MARKET_BREADTH, RSP, SPY

### 🔵 Risk-on/off — 중립
- **값**: 1.681843
- **상세**: SPHB/SPLV=1.6818 (Ratio, 무차원), 4W Δ=+0.0370
- **시리즈**: MARKET_RISK_ON, SPHB, SPLV

### 🟢 VIX Term — contango
- **값**: 0.9259
- **상세**: VIX3M=25.11, VIX/VIX3M=0.9259 (FRED VIXCLS/^VIX3M), VIX3M 4W Δ=+2.09
- **시리즈**: ^VIX3M, VIXCLS

### 🔵 섹터 로테이션 — 중립
- **값**: 1.9
- **상세**: XLK 4W=-7.02%, XLE 4W=-8.92%, XLK-XLE=+1.90%p, XLP 4W=-4.00%, 방어(XLP) > 기술 → risk-off 로테이션
- **시리즈**: XLK, XLE, XLP

### 🟠 신용 방향 — 긴축
- **값**: 0.731858
- **상세**: HYG/LQD=0.7319 (Ratio, OAS 아님), 4W Δ=-0.0138
- **시리즈**: HYG_LQD_RATIO, HYG, LQD

---
*Market Layer v1 — 보조 신호 6개. 공식 거시: fred_signals.md*