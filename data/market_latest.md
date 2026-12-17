# Market 보조지표 보고서

> **데이터 성격: 보조지표 (Supplementary)**
> - 공식 거시경제 기준: `fred_latest.md` (FRED API)
> - 본 파일: Yahoo Finance 일봉 — 시장·한국·breadth 보조
> - 단위: Index=지수 종가 | USD=ETF adjusted close | Ratio=무차원(절대값 해석 금지)
> - 미포함(FRED 사용): 금리, VIX, SP500, WTI, USD/KRW, USD/JPY, USD/CNY, CPI/PCE, 고용
> - fetch 1건이라도 실패 시 본 파일은 갱신되지 않음

Generated at: 2026-12-17 01:39:59 UTC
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

**기준일**: 2026-12-17


### 한국주식

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| KOSPI | D | 5,108.94 | 2026-12-17 | +98.90 | +41.50 | +1080.43 |
| KOSDAQ | D | 736.20 | 2026-12-17 | -4.32 | +73.39 | -193.63 |

### 미국지수

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| 나스닥 100 | D | 26,253 | 2026-12-16 | +524.20 | -749.10 | +1185.41 |
| 러셀 2000 | D | 2,606.77 | 2026-12-16 | +21.22 | -95.10 | +76.10 |

### 변동성

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| VIX 3개월 | D | 24.51 | 2026-12-16 | -1.32 | -0.47 | +4.83 |

### breadth

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| S&P 동일가중 ETF | D | 207.44 | 2026-12-15 | -2.79 | -11.49 | +17.07 |
| S&P 500 ETF | D | 688.57 | 2026-12-15 | -8.86 | -51.38 | +14.09 |

### risk

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| S&P 고베타 ETF | D | 123.48 | 2026-12-15 | -0.67 | -5.17 | +5.97 |
| S&P 저변동 ETF | D | 73.45 | 2026-12-15 | -1.00 | -4.76 | +3.45 |

### 섹터

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| 섹터:기술 | D | 152.00 | 2026-12-15 | -1.19 | -12.76 | +9.04 |
| 섹터:금융 | D | 52.81 | 2026-12-15 | -0.85 | -5.37 | -1.29 |
| 섹터:에너지 | D | 56.96 | 2026-12-15 | -1.32 | -6.73 | +12.71 |
| 섹터:필수소비 | D | 87.90 | 2026-12-15 | -1.15 | -4.70 | +10.60 |
| 섹터:유틸리티 | D | 41.89 | 2026-12-15 | -0.26 | -2.23 | +0.25 |
| 섹터:경기소비 | D | 113.66 | 2026-12-15 | -1.77 | -4.49 | -6.06 |

### 신용

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| 지역은행 ETF | D | 60.24 | 2026-12-15 | -1.31 | -11.95 | -5.28 |
| 하이일드 ETF | D | 76.07 | 2026-12-15 | -0.03 | -0.26 | +0.15 |
| IG 회사채 ETF | D | 104.07 | 2026-12-15 | +0.07 | +1.70 | -1.01 |

### 글로벌

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| 닛케이 225 | D | 59,118 | 2026-12-17 | +919.75 | +257.53 | +9814.51 |
| 항셍 | D | 22,126 | 2026-12-15 | -206.01 | -1381.81 | -3958.72 |
| 신흥국 ETF | D | 54.79 | 2026-12-15 | -0.89 | -3.28 | +2.33 |

### FX

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| AUD/JPY | D | 103.83 | 2026-12-17 | -0.20 | -3.15 | -1.22 |

### 파생

| 지표 | 주기 | 최신값 | 기준일 | 전기비 | 4W전비 | YoY비 |
| --- | --- | --- | --- | --- | --- | --- |
| 시장 Breadth | D | 0.30 | 2026-12-15 | -0.0002 | +0.0054 | +0.0190 |
| Risk-on/off | D | 1.68 | 2026-12-15 | +0.0136 | +0.0363 | +0.0025 |
| HY/IG 가격비 | D | 0.73 | 2026-12-15 | -0.0008 | -0.0148 | +0.0085 |

**비교 기간 범례**
- **전기비**: 전일 | **4W전비**: 20영업일 전 | **YoY비**: 252영업일 전

### Instruction for Claude

- **본 파일은 보조지표입니다.** 공식 거시 분석은 fred_latest.md를 기준으로 하세요.
- 충돌 시 항상 FRED(fred_latest.md)를 우선하세요.
- Ratio(unit) 지표는 무차원입니다. 절대값 기준 없이 전기/YoY 방향만 해석하세요.
- ETF(USD)와 Index는 다른 단위입니다. SP500(FRED)와 SPY(Yahoo)를 동일 지표로 취급하지 마세요.
- 값이 비어 있으면 해당 fetch가 실패했음을 의미합니다.