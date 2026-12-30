# Market 보조지표 보고서

> **데이터 성격: 보조지표 (Supplementary)**
> - 공식 거시경제 기준: `fred_latest.md` (FRED API)
> - 본 파일: Yahoo Finance 일봉 — 시장·한국·breadth 보조
> - 단위: Index=지수 종가 | USD=ETF adjusted close | Ratio=무차원(절대값 해석 금지)
> - 미포함(FRED 사용): 금리, VIX, SP500, WTI, USD/KRW, USD/JPY, USD/CNY, CPI/PCE, 고용
> - fetch 1건이라도 실패 시 본 파일은 갱신되지 않음

Generated at: 2026-12-30 01:44:45 UTC
Source: Yahoo Finance (unofficial) | Rows: 25 (fixed)

### Included Series (25개)

| # | Series ID | Category | Korean | English | Freq | Unit |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | ^KS11 | 한국주식 | KOSPI | KOSPI Index | D | Index |
| 2 | ^KQ11 | 한국주식 | KOSDAQ | KOSDAQ Index | D | Index |
| 3 | ^NDX | 미국지수 | 나스닥 100 | Nasdaq 100 | D | Index |
| 4 | ^RUT | 미국지수 | 러셀 2000 | Russell 2000 | D | Index |
| 5 | ^VIX3M | 변동성 | VIX 3개월 | VIX 3-Month | D | Index |
| 6 | RSP | breadth | S&P 동일가중 ETF | S&P Equal Weight ETF | D | USD |
| 7 | SPY | breadth | S&P 500 ETF | SPDR S&P 500 ETF | D | USD |
| 8 | SPHB | risk | S&P 고베타 ETF | S&P High Beta ETF | D | USD |
| 9 | SPLV | risk | S&P 저변동 ETF | S&P Low Vol ETF | D | USD |
| 10 | XLK | 섹터 | 섹터:기술 | Sector: Technology | D | USD |
| 11 | XLF | 섹터 | 섹터:금융 | Sector: Financials | D | USD |
| 12 | XLE | 섹터 | 섹터:에너지 | Sector: Energy | D | USD |
| 13 | XLP | 섹터 | 섹터:필수소비 | Sector: Staples | D | USD |
| 14 | XLU | 섹터 | 섹터:유틸리티 | Sector: Utilities | D | USD |
| 15 | XLY | 섹터 | 섹터:경기소비 | Sector: Discretionary | D | USD |
| 16 | KRE | 신용 | 지역은행 ETF | Regional Banks ETF | D | USD |
| 17 | HYG | 신용 | 하이일드 ETF | HY Credit ETF | D | USD |
| 18 | LQD | 신용 | IG 회사채 ETF | IG Credit ETF | D | USD |
| 19 | ^N225 | 글로벌 | 닛케이 225 | Nikkei 225 | D | Index |
| 20 | ^HSI | 글로벌 | 항셍 | Hang Seng Index | D | Index |
| 21 | EEM | 글로벌 | 신흥국 ETF | Emerging Markets ETF | D | USD |
| 22 | AUDJPY=X | FX | AUD/JPY | AUD/JPY FX | D | JPY_per_AUD |
| 23 | MARKET_BREADTH | 파생 | 시장 Breadth | RSP/SPY Ratio | D | Ratio |
| 24 | MARKET_RISK_ON | 파생 | Risk-on/off | SPHB/SPLV Ratio | D | Ratio |
| 25 | HYG_LQD_RATIO | 파생 | HY/IG 가격비 | HYG/LQD Ratio | D | Ratio |

## Market 보조 팩트 테이블

**기준일**: 2026-12-30


### 한국주식

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| KOSPI | D | 5,152.31 | 2026-12-30 | +13.22 | -68.86 | +1153.18 |
| KOSDAQ | D | 766.67 | 2026-12-30 | +28.97 | +30.12 | -149.44 |

### 미국지수

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| 나스닥 100 | D | 27,756 | 2026-12-29 | -168.86 | +690.34 | +2111.38 |
| 러셀 2000 | D | 2,686.33 | 2026-12-29 | -5.86 | -64.93 | +151.98 |

### 변동성

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| VIX 3개월 | D | 18.45 | 2026-12-29 | +0.20 | -4.18 | +0.68 |

### breadth

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| S&P 동일가중 ETF | D | 217.72 | 2026-12-28 | -0.13 | +0.16 | +26.94 |
| S&P 500 ETF | D | 738.58 | 2026-12-28 | -1.65 | +12.63 | +55.78 |

### risk

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| S&P 고베타 ETF | D | 135.85 | 2026-12-28 | -0.56 | +9.81 | +16.58 |
| S&P 저변동 ETF | D | 76.30 | 2026-12-28 | -0.02 | -1.92 | +6.03 |

### 섹터

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| 섹터:기술 | D | 167.34 | 2026-12-28 | -0.22 | +7.43 | +21.79 |
| 섹터:금융 | D | 55.98 | 2026-12-28 | -0.12 | -0.96 | +1.14 |
| 섹터:에너지 | D | 62.30 | 2026-12-28 | +0.22 | +1.04 | +19.08 |
| 섹터:필수소비 | D | 89.29 | 2026-12-28 | +0.28 | -2.46 | +13.41 |
| 섹터:유틸리티 | D | 43.63 | 2026-12-28 | -0.06 | +0.26 | +2.04 |
| 섹터:경기소비 | D | 118.51 | 2026-12-28 | -0.50 | -1.18 | -3.04 |

### 신용

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| 지역은행 ETF | D | 61.48 | 2026-12-28 | -0.06 | -8.33 | -3.60 |
| 하이일드 ETF | D | 76.29 | 2026-12-28 | -0.08 | +0.50 | +0.37 |
| IG 회사채 ETF | D | 102.92 | 2026-12-28 | -0.12 | -0.18 | -2.57 |

### 글로벌

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| 닛케이 225 | D | 61,013 | 2026-12-30 | +1065.44 | +656.86 | +10844.60 |
| 항셍 | D | 22,384 | 2026-12-28 | -313.86 | -311.22 | -3085.23 |
| 신흥국 ETF | D | 56.77 | 2026-12-28 | -0.34 | -0.53 | +3.38 |

### FX

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| AUD/JPY | D | 105.77 | 2026-12-30 | -0.13 | +0.22 | +0.69 |

### 파생

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| 시장 Breadth | D | 0.29 | 2026-12-28 | +0.0005 | -0.0049 | +0.0154 |
| Risk-on/off | D | 1.78 | 2026-12-28 | -0.0069 | +0.1691 | +0.0832 |
| HY/IG 가격비 | D | 0.74 | 2026-12-28 | +0.0001 | +0.0061 | +0.0215 |

**비교 기간 범례**
- **전기비**: 전일 | **4W전비**: 20영업일 전 | **YoY비**: 252영업일 전

### Instruction for Claude

- **본 파일은 보조지표입니다.** 공식 거시 분석은 fred_latest.md를 기준으로 하세요.
- 충돌 시 항상 FRED(fred_latest.md)를 우선하세요.
- Ratio(unit) 지표는 무차원입니다. 절대값 기준 없이 전기/YoY 방향만 해석하세요.
- ETF(USD)와 Index는 다른 단위입니다. SP500(FRED)와 SPY(Yahoo)를 동일 지표로 취급하지 마세요.
- 값이 비어 있으면 해당 fetch가 실패했음을 의미합니다.