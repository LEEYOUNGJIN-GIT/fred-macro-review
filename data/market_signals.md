# Market 보조 신호 대시보드

> **보조지표 신호 — fred_signals.md / fred_regime.md의 보완**
> - 공식 매크로 신호 18개·2x2 레짐: FRED 레이어만 사용
> - Ratio 신호: 무차원, 전기/YoY 방향만 해석 (절대값 기준 없음)
> - market_fetch 실패 시 본 파일 갱신 없음
> Data as-of: 2026-12-18 (oldest: 2026-12-16 ^KS11)
> Freshness: OK (oldest 2d ≤ 5d)
> Generated: 2026-12-18 00:05:23 UTC

## 신호 요약

| # | 신호 | 상태 | 값 | 핵심 요약 |
|---|------|------|-----|----------|
| 1 | 한국 주식 | 🟡 둔화 | 1.9400 | KOSPI YoY=+25.10%, KOSDAQ YoY=-21.22%, KOSPI 4W=-0.55% |
| 2 | Breadth | 🔵 중립 | 0.2956 | RSP/SPY=0.2956 (Ratio, 무차원), 4W Δ=+0.0006 |
| 3 | Risk-on/off | 🟢 risk-on | 1.8375 | SPHB/SPLV=1.8375 (Ratio, 무차원), 4W Δ=+0.1829 |
| 4 | VIX Term | 🟡 backwardation | 1.0800 | VIX3M=22.01, VIX/VIX3M=1.0800 (FRED VIXCLS/^VIX3M), VIX3M 4W Δ=-2.28 |
| 5 | 섹터 로테이션 | 🟢 확장 | 5.2600 | XLK 4W=+1.02%, XLE 4W=-4.24%, XLK-XLE=+5.26%p, XLP 4W=-3.47% |
| 6 | 신용 방향 | 🟠 긴축 | 0.7372 | HYG/LQD=0.7372 (Ratio, OAS 아님), 4W Δ=-0.0052 |

## 신호 상세

### 🟡 한국 주식 — 둔화
- **값**: 1.94
- **상세**: KOSPI YoY=+25.10%, KOSDAQ YoY=-21.22%, KOSPI 4W=-0.55%
- **시리즈**: ^KS11, ^KQ11

### 🔵 Breadth — 중립
- **값**: 0.295589
- **상세**: RSP/SPY=0.2956 (Ratio, 무차원), 4W Δ=+0.0006
- **시리즈**: MARKET_BREADTH, RSP, SPY

### 🟢 Risk-on/off — risk-on
- **값**: 1.837535
- **상세**: SPHB/SPLV=1.8375 (Ratio, 무차원), 4W Δ=+0.1829
- **시리즈**: MARKET_RISK_ON, SPHB, SPLV

### 🟡 VIX Term — backwardation
- **값**: 1.08
- **상세**: VIX3M=22.01, VIX/VIX3M=1.0800 (FRED VIXCLS/^VIX3M), VIX3M 4W Δ=-2.28
- **시리즈**: ^VIX3M, VIXCLS

### 🟢 섹터 로테이션 — 확장
- **값**: 5.26
- **상세**: XLK 4W=+1.02%, XLE 4W=-4.24%, XLK-XLE=+5.26%p, XLP 4W=-3.47%
- **시리즈**: XLK, XLE, XLP

### 🟠 신용 방향 — 긴축
- **값**: 0.737168
- **상세**: HYG/LQD=0.7372 (Ratio, OAS 아님), 4W Δ=-0.0052
- **시리즈**: HYG_LQD_RATIO, HYG, LQD

---
*Market Layer v1 — 보조 신호 6개. 공식 거시: fred_signals.md*