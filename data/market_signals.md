# Market 보조 신호 대시보드

> **보조지표 신호 — fred_signals.md / fred_regime.md의 보완**
> - 공식 매크로 신호 18개·2x2 레짐: FRED 레이어만 사용
> - Ratio 신호: 무차원, 전기/YoY 방향만 해석 (절대값 기준 없음)
> - market_fetch 실패 시 본 파일 갱신 없음
> Data as-of: 2026-12-31 (oldest: 2026-12-29 ^KS11)
> Freshness: OK (oldest 2d ≤ 5d)
> Generated: 2026-12-31 01:27:35 UTC

## 신호 요약

| # | 신호 | 상태 | 값 | 핵심 요약 |
|---|------|------|-----|----------|
| 1 | 한국 주식 | 🔵 중립 | 7.0700 | KOSPI YoY=+30.99%, KOSDAQ YoY=-16.84%, KOSPI 4W=+0.33% |
| 2 | Breadth | 🔵 중립 | 0.2952 | RSP/SPY=0.2952 (Ratio, 무차원), 4W Δ=-0.0016 |
| 3 | Risk-on/off | 🟢 risk-on | 1.7661 | SPHB/SPLV=1.7661 (Ratio, 무차원), 4W Δ=+0.0934 |
| 4 | VIX Term | 🟢 contango | 0.8133 | VIX3M=19.12, VIX/VIX3M=0.8133 (FRED VIXCLS/^VIX3M), VIX3M 4W Δ=-1.66 |
| 5 | 섹터 로테이션 | 🔵 중립 | 0.8000 | XLK 4W=+2.91%, XLE 4W=+2.11%, XLK-XLE=+0.80%p, XLP 4W=-1.17% |
| 6 | 신용 방향 | 🟢 완화 | 0.7422 | HYG/LQD=0.7422 (Ratio, OAS 아님), 4W Δ=+0.0067 |

## 신호 상세

### 🔵 한국 주식 — 중립
- **값**: 7.07
- **상세**: KOSPI YoY=+30.99%, KOSDAQ YoY=-16.84%, KOSPI 4W=+0.33%
- **시리즈**: ^KS11, ^KQ11

### 🔵 Breadth — 중립
- **값**: 0.295245
- **상세**: RSP/SPY=0.2952 (Ratio, 무차원), 4W Δ=-0.0016
- **시리즈**: MARKET_BREADTH, RSP, SPY

### 🟢 Risk-on/off — risk-on
- **값**: 1.766063
- **상세**: SPHB/SPLV=1.7661 (Ratio, 무차원), 4W Δ=+0.0934
- **시리즈**: MARKET_RISK_ON, SPHB, SPLV

### 🟢 VIX Term — contango
- **값**: 0.8133
- **상세**: VIX3M=19.12, VIX/VIX3M=0.8133 (FRED VIXCLS/^VIX3M), VIX3M 4W Δ=-1.66
- **시리즈**: ^VIX3M, VIXCLS

### 🔵 섹터 로테이션 — 중립
- **값**: 0.8
- **상세**: XLK 4W=+2.91%, XLE 4W=+2.11%, XLK-XLE=+0.80%p, XLP 4W=-1.17%
- **시리즈**: XLK, XLE, XLP

### 🟢 신용 방향 — 완화
- **값**: 0.742168
- **상세**: HYG/LQD=0.7422 (Ratio, OAS 아님), 4W Δ=+0.0067
- **시리즈**: HYG_LQD_RATIO, HYG, LQD

---
*Market Layer v1 — 보조 신호 6개. 공식 거시: fred_signals.md*