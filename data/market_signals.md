# Market 보조 신호 대시보드

> **보조지표 신호 — fred_signals.md / fred_regime.md의 보완**
> - 공식 매크로 신호 18개·2x2 레짐: FRED 레이어만 사용
> - Ratio 신호: 무차원, 전기/YoY 방향만 해석 (절대값 기준 없음)
> - market_fetch 실패 시 본 파일 갱신 없음
> Data as-of: 2026-12-16 (oldest: 2026-12-14 ^NDX)
> Freshness: OK (oldest 2d ≤ 5d)
> Generated: 2026-12-16 09:23:41 UTC

## 신호 요약

| # | 신호 | 상태 | 값 | 핵심 요약 |
|---|------|------|-----|----------|
| 1 | 한국 주식 | 🟡 둔화 | 1.7300 | KOSPI YoY=+24.86%, KOSDAQ YoY=-21.40%, KOSPI 4W=+1.43% |
| 2 | Breadth | 🔵 균형 | 0.3014 | RSP/SPY=0.3014 (Ratio, 무차원), 4W Δ=+0.0083, 4W 상승=breadth 개선 |
| 3 | Risk-on/off | 🔵 중립 | 1.6676 | SPHB/SPLV=1.6676 (Ratio, 무차원), 4W Δ=-0.0383 |
| 4 | VIX Term | 🔵 중립 | 0.9820 | VIX3M=25.06, VIX/VIX3M=0.9820 (FRED VIXCLS/^VIX3M), VIX3M 4W Δ=+4.44 |
| 5 | 섹터 로테이션 | 🔵 중립 | 0.2400 | XLK 4W=-10.04%, XLE 4W=-10.28%, XLK-XLE=+0.24%p, XLP 4W=-3.57%, 방어(XLP) > 기술 → risk-off 로테이션 |
| 6 | 신용 방향 | 🟠 긴축 | 0.7317 | HYG/LQD=0.7317 (Ratio, OAS 아님), 4W Δ=-0.0159 |

## 신호 상세

### 🟡 한국 주식 — 둔화
- **값**: 1.73
- **상세**: KOSPI YoY=+24.86%, KOSDAQ YoY=-21.40%, KOSPI 4W=+1.43%
- **시리즈**: ^KS11, ^KQ11

### 🔵 Breadth — 균형
- **값**: 0.301435
- **상세**: RSP/SPY=0.3014 (Ratio, 무차원), 4W Δ=+0.0083, 4W 상승=breadth 개선
- **시리즈**: MARKET_BREADTH, RSP, SPY

### 🔵 Risk-on/off — 중립
- **값**: 1.667562
- **상세**: SPHB/SPLV=1.6676 (Ratio, 무차원), 4W Δ=-0.0383
- **시리즈**: MARKET_RISK_ON, SPHB, SPLV

### 🔵 VIX Term — 중립
- **값**: 0.982
- **상세**: VIX3M=25.06, VIX/VIX3M=0.9820 (FRED VIXCLS/^VIX3M), VIX3M 4W Δ=+4.44
- **시리즈**: ^VIX3M, VIXCLS

### 🔵 섹터 로테이션 — 중립
- **값**: 0.24
- **상세**: XLK 4W=-10.04%, XLE 4W=-10.28%, XLK-XLE=+0.24%p, XLP 4W=-3.57%, 방어(XLP) > 기술 → risk-off 로테이션
- **시리즈**: XLK, XLE, XLP

### 🟠 신용 방향 — 긴축
- **값**: 0.731731
- **상세**: HYG/LQD=0.7317 (Ratio, OAS 아님), 4W Δ=-0.0159
- **시리즈**: HYG_LQD_RATIO, HYG, LQD

---
*Market Layer v1 — 보조 신호 6개. 공식 거시: fred_signals.md*