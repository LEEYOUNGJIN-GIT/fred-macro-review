# Market 보조 신호 대시보드

> **보조지표 신호 — fred_signals.md / fred_regime.md의 보완**
> - 공식 매크로 신호 18개·2x2 레짐: FRED 레이어만 사용
> - Ratio 신호: 무차원, 전기/YoY 방향만 해석 (절대값 기준 없음)
> - market_fetch 실패 시 본 파일 갱신 없음
> Data as-of: 2026-12-10 (oldest: 2026-12-09 ^NDX)
> Freshness: OK (oldest 1d ≤ 5d)
> Generated: 2026-12-10 09:08:43 UTC

## 신호 요약

| # | 신호 | 상태 | 값 | 핵심 요약 |
|---|------|------|-----|----------|
| 1 | 한국 주식 | 🔵 중립 | 8.3400 | KOSPI YoY=+36.28%, KOSDAQ YoY=-19.60%, KOSPI 4W=+0.16% |
| 2 | Breadth | 🔵 균형 | 0.3012 | RSP/SPY=0.3012 (Ratio, 무차원), 4W Δ=+0.0066, 4W 상승=breadth 개선 |
| 3 | Risk-on/off | 🔵 중립 | 1.6954 | SPHB/SPLV=1.6954 (Ratio, 무차원), 4W Δ=-0.0227 |
| 4 | VIX Term | 🔵 중립 | 0.9887 | VIX3M=22.08, VIX/VIX3M=0.9887 (FRED VIXCLS/^VIX3M), VIX3M 4W Δ=+1.44 |
| 5 | 섹터 로테이션 | 🟠 경계 | -5.7400 | XLK 4W=-4.76%, XLE 4W=+0.98%, XLK-XLE=-5.74%p, XLP 4W=+0.40%, 방어(XLP) > 기술 → risk-off 로테이션 |
| 6 | 신용 방향 | 🟠 긴축 | 0.7364 | HYG/LQD=0.7364 (Ratio, OAS 아님), 4W Δ=-0.0058 |

## 신호 상세

### 🔵 한국 주식 — 중립
- **값**: 8.34
- **상세**: KOSPI YoY=+36.28%, KOSDAQ YoY=-19.60%, KOSPI 4W=+0.16%
- **시리즈**: ^KS11, ^KQ11

### 🔵 Breadth — 균형
- **값**: 0.301152
- **상세**: RSP/SPY=0.3012 (Ratio, 무차원), 4W Δ=+0.0066, 4W 상승=breadth 개선
- **시리즈**: MARKET_BREADTH, RSP, SPY

### 🔵 Risk-on/off — 중립
- **값**: 1.695432
- **상세**: SPHB/SPLV=1.6954 (Ratio, 무차원), 4W Δ=-0.0227
- **시리즈**: MARKET_RISK_ON, SPHB, SPLV

### 🔵 VIX Term — 중립
- **값**: 0.9887
- **상세**: VIX3M=22.08, VIX/VIX3M=0.9887 (FRED VIXCLS/^VIX3M), VIX3M 4W Δ=+1.44
- **시리즈**: ^VIX3M, VIXCLS

### 🟠 섹터 로테이션 — 경계
- **값**: -5.74
- **상세**: XLK 4W=-4.76%, XLE 4W=+0.98%, XLK-XLE=-5.74%p, XLP 4W=+0.40%, 방어(XLP) > 기술 → risk-off 로테이션
- **시리즈**: XLK, XLE, XLP

### 🟠 신용 방향 — 긴축
- **값**: 0.736446
- **상세**: HYG/LQD=0.7364 (Ratio, OAS 아님), 4W Δ=-0.0058
- **시리즈**: HYG_LQD_RATIO, HYG, LQD

---
*Market Layer v1 — 보조 신호 6개. 공식 거시: fred_signals.md*