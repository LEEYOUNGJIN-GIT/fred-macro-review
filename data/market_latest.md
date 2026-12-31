# Market 보조지표 보고서

> **데이터 성격: 보조지표 (Supplementary)**
> - 공식 거시경제 기준: `fred_latest.md` (FRED API)
> - 본 파일: Yahoo Finance 일봉 — 시장·한국·breadth 보조
> - 단위: Index=지수 종가 | USD=ETF adjusted close | Ratio=무차원(절대값 해석 금지)
> - 미포함(FRED 사용): 금리, VIX, SP500, WTI, USD/KRW, USD/JPY, USD/CNY, CPI/PCE, 고용
> - fetch 1건이라도 실패 시 본 파일은 갱신되지 않음

Generated at: 2026-12-31 01:27:35 UTC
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

**기준일**: 2026-12-31


### 한국주식

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| KOSPI | D | 5,238.44 | 2026-12-29 | +99.35 | +17.27 | +1239.31 |
| KOSDAQ | D | 761.80 | 2026-12-29 | +24.10 | +25.25 | -154.31 |

### 미국지수

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| 나스닥 100 | D | 27,555 | 2026-12-30 | -200.59 | +31.41 | +2029.62 |
| 러셀 2000 | D | 2,645.17 | 2026-12-30 | -41.16 | -120.89 | +125.37 |

### 변동성

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| VIX 3개월 | D | 19.12 | 2026-12-30 | +0.67 | -1.66 | +1.30 |

### breadth

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| S&P 동일가중 ETF | D | 217.38 | 2026-12-29 | -0.34 | +0.50 | +26.55 |
| S&P 500 ETF | D | 736.27 | 2026-12-29 | -2.31 | +5.73 | +53.54 |

### risk

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| S&P 고베타 ETF | D | 134.68 | 2026-12-29 | -1.17 | +5.10 | +15.68 |
| S&P 저변동 ETF | D | 76.26 | 2026-12-29 | -0.04 | -1.21 | +6.02 |

### 섹터

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| 섹터:기술 | D | 166.30 | 2026-12-29 | -1.04 | +4.70 | +20.52 |
| 섹터:금융 | D | 55.97 | 2026-12-29 | -0.01 | -0.68 | +1.24 |
| 섹터:에너지 | D | 63.11 | 2026-12-29 | +0.81 | +1.30 | +20.06 |
| 섹터:필수소비 | D | 89.24 | 2026-12-29 | -0.05 | -1.06 | +13.26 |
| 섹터:유틸리티 | D | 43.59 | 2026-12-29 | -0.04 | +0.38 | +2.03 |
| 섹터:경기소비 | D | 118.42 | 2026-12-29 | -0.09 | -1.59 | -2.60 |

### 신용

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| 지역은행 ETF | D | 61.18 | 2026-12-29 | -0.30 | -7.70 | -3.69 |
| 하이일드 ETF | D | 76.28 | 2026-12-29 | -0.01 | +0.48 | +0.39 |
| IG 회사채 ETF | D | 102.78 | 2026-12-29 | -0.14 | -0.29 | -2.70 |

### 글로벌

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| 닛케이 225 | D | 60,756 | 2026-12-29 | +808.54 | +399.96 | +10587.70 |
| 항셍 | D | 22,496 | 2026-12-29 | +112.54 | -406.34 | -3002.04 |
| 신흥국 ETF | D | 56.73 | 2026-12-29 | -0.04 | -2.20 | +2.97 |

### FX

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| AUD/JPY | D | 105.12 | 2026-12-31 | -0.57 | -1.31 | -0.61 |

### 파생

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| 시장 Breadth | D | 0.30 | 2026-12-29 | +0.0005 | -0.0016 | +0.0157 |
| Risk-on/off | D | 1.77 | 2026-12-29 | -0.0144 | +0.0934 | +0.0719 |
| HY/IG 가격비 | D | 0.74 | 2026-12-29 | +0.0009 | +0.0067 | +0.0227 |

**비교 기간 범례**
- **전기비**: 전일 | **4W전비**: 20영업일 전 | **YoY비**: 252영업일 전

### Instruction for Claude

- **본 파일은 보조지표입니다.** 공식 거시 분석은 fred_latest.md를 기준으로 하세요.
- 충돌 시 항상 FRED(fred_latest.md)를 우선하세요.
- Ratio(unit) 지표는 무차원입니다. 절대값 기준 없이 전기/YoY 방향만 해석하세요.
- ETF(USD)와 Index는 다른 단위입니다. SP500(FRED)와 SPY(Yahoo)를 동일 지표로 취급하지 마세요.
- 값이 비어 있으면 해당 fetch가 실패했음을 의미합니다.