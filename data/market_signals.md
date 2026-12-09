# Market 보조 신호 대시보드

> **보조지표 신호 — fred_signals.md / fred_regime.md의 보완**
> - 공식 매크로 신호 18개·2x2 레짐: FRED 레이어만 사용
> - Ratio 신호: 무차원, 전기/YoY 방향만 해석 (절대값 기준 없음)
> - market_fetch 실패 시 본 파일 갱신 없음
> Data as-of: 2026-12-09 (oldest: 2026-12-08 ^NDX)
> Freshness: OK (oldest 1d ≤ 5d)
> Generated: 2026-12-09 05:15:12 UTC

## 신호 요약

| # | 신호 | 상태 | 값 | 핵심 요약 |
|---|------|------|-----|----------|
| 1 | 한국 주식 | 🔵 중립 | 7.4300 | KOSPI YoY=+32.30%, KOSDAQ YoY=-17.43%, KOSPI 4W=-1.87% |
| 2 | Breadth | 🔵 균형 | 0.3007 | RSP/SPY=0.3007 (Ratio, 무차원), 4W Δ=+0.0071, 4W 상승=breadth 개선 |
| 3 | Risk-on/off | 🔵 중립 | 1.6511 | SPHB/SPLV=1.6511 (Ratio, 무차원), 4W Δ=-0.0944 |
| 4 | VIX Term | 🔵 중립 | 1.0193 | VIX3M=22.82, VIX/VIX3M=1.0193 (FRED VIXCLS/^VIX3M), VIX3M 4W Δ=+1.97 |
| 5 | 섹터 로테이션 | 🟠 경계 | -7.7900 | XLK 4W=-6.63%, XLE 4W=+1.16%, XLK-XLE=-7.79%p, XLP 4W=+1.20%, 방어(XLP) > 기술 → risk-off 로테이션 |
| 6 | 신용 방향 | 🔵 중립 | 0.7383 | HYG/LQD=0.7383 (Ratio, OAS 아님), 4W Δ=-0.0023 |

## 신호 상세

### 🔵 한국 주식 — 중립
- **값**: 7.43
- **상세**: KOSPI YoY=+32.30%, KOSDAQ YoY=-17.43%, KOSPI 4W=-1.87%
- **시리즈**: ^KS11, ^KQ11

### 🔵 Breadth — 균형
- **값**: 0.300652
- **상세**: RSP/SPY=0.3007 (Ratio, 무차원), 4W Δ=+0.0071, 4W 상승=breadth 개선
- **시리즈**: MARKET_BREADTH, RSP, SPY

### 🔵 Risk-on/off — 중립
- **값**: 1.651118
- **상세**: SPHB/SPLV=1.6511 (Ratio, 무차원), 4W Δ=-0.0944
- **시리즈**: MARKET_RISK_ON, SPHB, SPLV

### 🔵 VIX Term — 중립
- **값**: 1.0193
- **상세**: VIX3M=22.82, VIX/VIX3M=1.0193 (FRED VIXCLS/^VIX3M), VIX3M 4W Δ=+1.97
- **시리즈**: ^VIX3M, VIXCLS

### 🟠 섹터 로테이션 — 경계
- **값**: -7.79
- **상세**: XLK 4W=-6.63%, XLE 4W=+1.16%, XLK-XLE=-7.79%p, XLP 4W=+1.20%, 방어(XLP) > 기술 → risk-off 로테이션
- **시리즈**: XLK, XLE, XLP

### 🔵 신용 방향 — 중립
- **값**: 0.738254
- **상세**: HYG/LQD=0.7383 (Ratio, OAS 아님), 4W Δ=-0.0023
- **시리즈**: HYG_LQD_RATIO, HYG, LQD

---
*Market Layer v1 — 보조 신호 6개. 공식 거시: fred_signals.md*