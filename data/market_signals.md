# Market 보조 신호 대시보드

> **보조지표 신호 — fred_signals.md / fred_regime.md의 보완**
> - 공식 매크로 신호 18개·2x2 레짐: FRED 레이어만 사용
> - Ratio 신호: 무차원, 전기/YoY 방향만 해석 (절대값 기준 없음)
> - market_fetch 실패 시 본 파일 갱신 없음
> Data as-of: 2026-12-03 (oldest: 2026-12-02 ^KS11)
> Freshness: OK (oldest 1d ≤ 5d)
> Generated: 2026-12-03 20:48:47 UTC

## 신호 요약

| # | 신호 | 상태 | 값 | 핵심 요약 |
|---|------|------|-----|----------|
| 1 | 한국 주식 | 🔵 중립 | 7.8300 | KOSPI YoY=+33.56%, KOSDAQ YoY=-17.91%, KOSPI 4W=-5.89% |
| 2 | Breadth | 🔵 중립 | 0.2978 | RSP/SPY=0.2978 (Ratio, 무차원), 4W Δ=+0.0066, 4W 상승=breadth 개선 |
| 3 | Risk-on/off | 🟢 risk-on | 1.7548 | SPHB/SPLV=1.7548 (Ratio, 무차원), 4W Δ=+0.0168 |
| 4 | VIX Term | 🟢 contango | 0.8940 | VIX3M=20.56, VIX/VIX3M=0.8940 (FRED VIXCLS/^VIX3M), VIX3M 4W Δ=+1.76 |
| 5 | 섹터 로테이션 | 🟠 경계 | -4.4800 | XLK 4W=-5.59%, XLE 4W=-1.11%, XLK-XLE=-4.48%p, XLP 4W=-0.29%, 방어(XLP) > 기술 → risk-off 로테이션 |
| 6 | 신용 방향 | 🔵 중립 | 0.7412 | HYG/LQD=0.7412 (Ratio, OAS 아님), 4W Δ=-0.0006 |

## 신호 상세

### 🔵 한국 주식 — 중립
- **값**: 7.83
- **상세**: KOSPI YoY=+33.56%, KOSDAQ YoY=-17.91%, KOSPI 4W=-5.89%
- **시리즈**: ^KS11, ^KQ11

### 🔵 Breadth — 중립
- **값**: 0.297797
- **상세**: RSP/SPY=0.2978 (Ratio, 무차원), 4W Δ=+0.0066, 4W 상승=breadth 개선
- **시리즈**: MARKET_BREADTH, RSP, SPY

### 🟢 Risk-on/off — risk-on
- **값**: 1.754774
- **상세**: SPHB/SPLV=1.7548 (Ratio, 무차원), 4W Δ=+0.0168
- **시리즈**: MARKET_RISK_ON, SPHB, SPLV

### 🟢 VIX Term — contango
- **값**: 0.894
- **상세**: VIX3M=20.56, VIX/VIX3M=0.8940 (FRED VIXCLS/^VIX3M), VIX3M 4W Δ=+1.76
- **시리즈**: ^VIX3M, VIXCLS

### 🟠 섹터 로테이션 — 경계
- **값**: -4.48
- **상세**: XLK 4W=-5.59%, XLE 4W=-1.11%, XLK-XLE=-4.48%p, XLP 4W=-0.29%, 방어(XLP) > 기술 → risk-off 로테이션
- **시리즈**: XLK, XLE, XLP

### 🔵 신용 방향 — 중립
- **값**: 0.741244
- **상세**: HYG/LQD=0.7412 (Ratio, OAS 아님), 4W Δ=-0.0006
- **시리즈**: HYG_LQD_RATIO, HYG, LQD

---
*Market Layer v1 — 보조 신호 6개. 공식 거시: fred_signals.md*