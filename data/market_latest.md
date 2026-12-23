# Market 보조지표 보고서

> **데이터 성격: 보조지표 (Supplementary)**
> - 공식 거시경제 기준: `fred_latest.md` (FRED API)
> - 본 파일: Yahoo Finance 일봉 — 시장·한국·breadth 보조
> - 단위: Index=지수 종가 | USD=ETF adjusted close | Ratio=무차원(절대값 해석 금지)
> - 미포함(FRED 사용): 금리, VIX, SP500, WTI, USD/KRW, USD/JPY, USD/CNY, CPI/PCE, 고용
> - fetch 1건이라도 실패 시 본 파일은 갱신되지 않음

Generated at: 2026-12-23 00:56:23 UTC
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

**기준일**: 2026-12-23


### 한국주식

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| KOSPI | D | 5,305.12 | 2026-12-23 | +14.78 | +299.09 | +1170.12 |
| KOSDAQ | D | 746.54 | 2026-12-23 | -12.65 | +80.66 | -188.46 |

### 미국지수

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| 나스닥 100 | D | 27,528 | 2026-12-22 | -369.66 | +782.16 | +2182.08 |
| 러셀 2000 | D | 2,676.87 | 2026-12-22 | -18.79 | +7.21 | +147.44 |

### 변동성

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| VIX 3개월 | D | 20.13 | 2026-12-22 | +0.24 | -5.37 | +1.88 |

### breadth

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| S&P 동일가중 ETF | D | 214.52 | 2026-12-22 | -0.27 | +2.50 | +25.39 |
| S&P 500 ETF | D | 728.70 | 2026-12-22 | -2.78 | +8.76 | +55.58 |

### risk

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| S&P 고베타 ETF | D | 134.42 | 2026-12-22 | -3.76 | +7.64 | +16.38 |
| S&P 저변동 ETF | D | 75.11 | 2026-12-22 | +0.53 | -1.33 | +5.56 |

### 섹터

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| 섹터:기술 | D | 164.74 | 2026-12-22 | -3.85 | +2.61 | +21.10 |
| 섹터:금융 | D | 55.25 | 2026-12-22 | +0.30 | -0.18 | +1.47 |
| 섹터:에너지 | D | 61.45 | 2026-12-22 | +0.90 | +1.98 | +18.83 |
| 섹터:필수소비 | D | 87.96 | 2026-12-22 | +0.70 | -1.52 | +12.05 |
| 섹터:유틸리티 | D | 43.09 | 2026-12-22 | +0.25 | +0.12 | +1.98 |
| 섹터:경기소비 | D | 118.08 | 2026-12-22 | +0.54 | +1.42 | -2.50 |

### 신용

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| 지역은행 ETF | D | 60.61 | 2026-12-22 | -0.09 | -8.39 | -4.56 |
| 하이일드 ETF | D | 76.12 | 2026-12-22 | -0.04 | +0.41 | +0.46 |
| IG 회사채 ETF | D | 102.92 | 2026-12-22 | -0.05 | -0.11 | -2.07 |

### 글로벌

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| 닛케이 225 | D | 60,806 | 2026-12-23 | -633.13 | +2161.00 | +10223.69 |
| 항셍 | D | 22,215 | 2026-12-21 | +208.16 | -168.94 | -3315.71 |
| 신흥국 ETF | D | 56.69 | 2026-12-22 | -0.85 | -0.34 | +3.99 |

### FX

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| AUD/JPY | D | 105.13 | 2026-12-23 | +0.14 | -0.51 | +0.20 |

### 파생

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| 시장 Breadth | D | 0.29 | 2026-12-22 | +0.0007 | -0.0001 | +0.0134 |
| Risk-on/off | D | 1.79 | 2026-12-22 | -0.0631 | +0.1311 | +0.0925 |
| HY/IG 가격비 | D | 0.74 | 2026-12-22 | -0.0000 | +0.0048 | +0.0190 |

**비교 기간 범례**
- **전기비**: 전일 | **4W전비**: 20영업일 전 | **YoY비**: 252영업일 전

### Instruction for Claude

- **본 파일은 보조지표입니다.** 공식 거시 분석은 fred_latest.md를 기준으로 하세요.
- 충돌 시 항상 FRED(fred_latest.md)를 우선하세요.
- Ratio(unit) 지표는 무차원입니다. 절대값 기준 없이 전기/YoY 방향만 해석하세요.
- ETF(USD)와 Index는 다른 단위입니다. SP500(FRED)와 SPY(Yahoo)를 동일 지표로 취급하지 마세요.
- 값이 비어 있으면 해당 fetch가 실패했음을 의미합니다.