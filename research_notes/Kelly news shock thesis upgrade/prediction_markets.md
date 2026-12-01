# Prediction-Market Price Efficiency, Calibration, News Incorporation, Microstructure and Liquidity (focus: Polymarket/Kalshi 2023–2026)

Verification legend: **[V]** = checked on a primary or bibliographic page (journal/RePEc/SSRN/arXiv/author page) during this research run. **[V-abs]** = abstract page fetched, full text not read. **[S]** = only from search-engine snippets or press coverage of the paper. **[U]** = from prior knowledge, NOT verified in this run; check before citing.

Research budget note: ~17 tool calls. arXiv IDs of form 26xx.xxxxx are 2026 preprints (current date Nov 2026); the ones fetched resolved to real abstract pages.

---

## Q1. Classic results (prices as probabilities, FLB, calibration over horizon, trader heterogeneity, IEM, speed of news incorporation)

### Takeaway
The classics establish that (i) prediction-market prices are roughly calibrated but carry a favorite–longshot bias (FLB) that grows with time to expiry, (ii) FLB is better explained by probability misperception than risk-love, (iii) traders are heterogeneous and often trade one direction persistently, and (iv) when news is clean and timestamped (goals on Betfair), prices update "swiftly and fully" with no post-news drift. The thesis finding of ~58% pass-through and drift in touch contracts sits against that "fast and full" benchmark.

### Cited Findings
- **Croxson & Reade, "Information and efficiency: goal arrival in soccer betting," Economic Journal 124(575): 62–91 (2014; online 2013), DOI 10.1111/ecoj.12033** [V bibliographic]. Use Betfair high-frequency in-play prices; identification from goals scored on the "cusp" of half-time, so that the half-time break provides a window in which no new information arrives. Conclusion: "prices update swiftly and fully." — [EconPapers](https://econpapers.repec.org/RePEc:wly:econjl:v:124:y:2014:i:575:p:62-91); [Reading repository](https://centaur.reading.ac.uk/34884/); working paper version Birmingham DP 11-01 (2011) — [IDEAS](https://ideas.repec.org:443/p/bir/birmec/11-01.html)
  - Sample summarized by a later paper as 53 matches with a goal just before half-time; prices do not drift after the goal during the break. — [NYU Abu Dhabi WP 2020/0058](https://nyuad.nyu.edu/content/dam/nyuad/academics/divisions/social-science/working-papers/2020/0058.pdf) [S]
  - Exact seconds-to-incorporation figure: **not verified** in this run [U]. Do not quote a specific latency without opening the paper.
- **Page & Clemen, "Do Prediction Markets Produce Well-Calibrated Probability Forecasts?" Economic Journal 123(568): 491–513 (May 2013), DOI 10.1111/j.1468-0297.2012.02561.x** [V bibliographic, abstract via Duke]. Intrade data; markets "reasonably well calibrated" for short horizons, but prices for events further in the future "significantly biased"; evidence of FLB for events some time in the future; claims to be first to model the time dimension of calibration. — [Duke Scholars](https://scholars.duke.edu/publication/765630); [PDF on author page](https://people.duke.edu/~clemen/bio/Published%20Papers/45.PredictionMarkets-Page&Clemen-EJ-2013.pdf); [IDEAS](https://ideas.repec.org/a/ecj/econjl/v123y2013i568p491-513.html)
  - Proposed mechanism (time preference / capital lock-up makes long-dated favorites cheap): [U] as to the exact wording; check the PDF.
- **Snowberg & Wolfers, "Explaining the Favorite-Longshot Bias: Is it Risk-Love or Misperceptions?" JPE 118(4): 723–746 (2010); NBER WP 15923** [V]. US horse-race data; concludes misperceptions of probability (prospect-theory-style probability weighting), not risk-love, drive the FLB. — [NBER w15923](https://www.nber.org/papers/w15923); [Wharton Mack Institute](https://mackinstitute.wharton.upenn.edu/2010/explaining-the-favorite-longshot-bias-is-it-risk-love-or-misperceptions/)
  - Caution: in prediction-market papers FLB is often defined via bid-ask midpoint overestimating probability at long odds, which differs from the racetrack definition. — [datagolf note](https://datagolf.com/fav-longshot-not-a-bias) [S]
- **Rothschild & Sethi, "Trading Strategies and Market Microstructure: Evidence from a Prediction Market," Journal of Prediction Markets 10(1): 1–29 (2016)** [V bibliographic]. Transaction-level account data from Intrade's 2012 presidential winner market over its full ~2-year life; accounts partitioned into six strategy categories (incl. arbitrageurs); most directional traders bet consistently in a single direction, unlike information traders in canonical microstructure models. Earlier title: "Wishful Thinking, Manipulation, and the Wisdom of Crowds." — [SSRN 2322420](https://papers.ssrn.com/abstract=2322420); [Journal page](https://www.ubplj.org/index.php/jpm/article/view/1179); [WP PDF](https://researchdmr.com/files/JournalofPredictionMarkets2016WP.pdf)
  - Widely-cited finding that a single large trader moved Intrade Romney prices in 2012 (a "manipulation" case study): [U] — consistent with the earlier title but not checked.
- **Rothschild & Pennock, "The extent of price misalignment in prediction markets"** (NBER Market Design conference 2012) — cross-exchange misalignment between Intrade/Betfair. — [NBER conference PDF](https://conference.nber.org/confer/2012/MDf12/Rothschild_Pennock.pdf) [S; contents not read]
- **Wolfers & Zitzewitz, "Prediction Markets," Journal of Economic Perspectives 18(2): 107–126 (2004)** [U]. Survey; argues prices aggregate information, reports IEM/TradeSports evidence, discusses FLB and manipulation attempts that failed to persist. URL to verify: https://www.aeaweb.org/articles?id=10.1257/0895330041371321
- **Wolfers & Zitzewitz, "Interpreting Prediction Market Prices as Probabilities," NBER WP 12200 (2006)** [U]. Shows that under log utility and heterogeneous beliefs, the price equals the mean belief; with other utilities, deviations are typically small except near 0/1. URL to verify: https://www.nber.org/papers/w12200
- **Manski, "Interpreting the predictions of prediction markets," Economics Letters 91(3): 425–429 (2006)** [U]. Counterpoint: with risk-neutral traders with heterogeneous beliefs and budget constraints, the price identifies only a quantile of the belief distribution and can be far from the mean belief; sets bounds. Not found by search in this run.
- **Berg, Nelson & Rietz, "Prediction market accuracy in the long run," International Journal of Forecasting 24(2): 285–300 (2008)** [U]. IEM vote-share markets beat 964 polls ~74% of the time across 1988–2004 elections (figure from memory; verify). Also Berg, Forsythe, Nelson & Rietz (2008, Handbook of Experimental Economics Results) [U].

### Inferences
- The cleanest speed-of-incorporation precedent (Croxson & Reade) uses news with an exact timestamp and an enforced no-news window. The thesis cannot replicate this with daily news shocks; the 24h horizon means "slow incorporation" and "noisy 24h measurement" are confounded. A precise-timestamp subsample (earnings releases with known time stamps) would be the closest analog.
- Page & Clemen's horizon-dependent FLB is directly relevant to the touch-contract overpricing result: touch ("hit K before T") contracts are low-probability, long-ish horizon, path-dependent claims, exactly where FLB/misperception is expected to be largest.
- Manski vs Wolfers–Zitzewitz is the theoretical frame for the thesis' choice to model in log-odds: the price-as-probability interpretation is an assumption, and FLB/partial pass-through are consistent with Manski-type wedges.

### Gaps
- Croxson & Reade exact latency numbers, W&W 2004/2006, Manski 2006, Berg–Nelson–Rietz numbers were not verified on primary pages in this run.

---

## Q2. Recent Polymarket / Kalshi / crypto prediction-market papers (2023–2026)

### Takeaway
2025–2026 produced a burst of large-sample Polymarket/Kalshi papers using on-chain or exchange trade data (hundreds of millions to >1B trades). Consistent themes: FLB exists but magnitude depends on aggregation; calibration is conditional on domain and horizon (political markets underconfident); profits concentrate in liquidity-providing limit-order traders; ~25% of Polymarket volume may be wash trading; Kalshi lags fed funds futures by seconds and has ~1/140 the depth. None of the verified papers studies single-stock price ladders vs. the underlying stock's news, which is the thesis' niche.

### Cited Findings
**Efficiency / calibration / FLB**
- **Cardozo & Rivero-Wildemauwe, "The Favorite-Longshot Bias in Prediction Markets: Evidence from Polymarket," arXiv 2609.12878 (11 Sep 2026)** [V-abs]. 588M trades, 2.48M accounts. Purchases <10¢ lose 19.3¢ per $; purchases ≥90¢ earn 0.83¢. Equal-weighted longshots lose 6.3¢ per $, but grouped by parent event they gain 4.1¢ — FLB size depends on grouping. Present in Crypto and Politics, absent in Sports. Top-decile longshot buyers make 26.6% of next-month low-price purchases with similar returns; top-decile favorite buyers earn less. — [arXiv](https://arxiv.org/abs/2609.12878)
- **Le, "Decomposing Crowd Wisdom: Domain-Specific Calibration Dynamics in Prediction Markets," arXiv 2602.19520 (Feb 2026; v2 Aug 2026)** [V-abs]. ~353M trades, 429k binary contracts, Kalshi + Polymarket. Logistic recalibration slopes by domain × time-to-resolution × trade size; Bayesian measurement-error model; market/event-clustered bootstrap. Decomposition explains 87.3% in-sample / 71.5% out-of-sample of calibration-slope variance (Kalshi). Most robust: political markets underconfident (too close to 50%), replicates on Polymarket. Large political trades on Kalshi compress further toward 50% (slope gap ≈ ½), not robust on Polymarket. ~Half of raw variation in slopes is estimation noise. "Calibration is therefore conditional." — [arXiv](https://arxiv.org/abs/2602.19520)
  - Search snippet of the same paper: sports markets well calibrated at short/medium horizons but sharply underconfident beyond one month [S]. — [arXiv v1 PDF](https://arxiv.org/pdf/2602.19520v1)
- **Fan, Sun & Zhao, "Whether Is Not When: Separating Occurrence from Timing in Polymarket Prices," arXiv 2610.36639 (27 Oct 2026)** [V-abs]. ~1.24B on-chain trades, 2.37M markets through Sep 2026; 208 unscheduled geopolitical events; 338 deadline ladders (1,551 contracts). One day before first web report, prices anticipated 56% of geopolitical events but all 51 scheduled central-bank decisions. Only ~1/8 of information in prices concerns timing; high price signals "likely," not "imminent"; ladder-level reading beats single contracts. Exact log-score decomposition into occurrence vs timing. — [arXiv](https://arxiv.org/abs/2610.36639)
- **Ibrahim & Zaki, "Price Dislocations, News Citations, and Epistemic Leverage on Polymarket," arXiv 2609.06005 (5 Sep 2026)** [V-abs]. 173.7M signed trades; 6,990 news articles (2024–25) citing market odds; LLM matcher (human-validated) links 918 sentences to markets. 44,976 "dislocations" (≥5pp moves with concentrated one-sided flow). Event study with matched baselines and permutation tests: citation rate ~33% higher after dislocations (τ=0.283, p=0.001); prominence (β=0.610) predicts citation more than move size (β=0.159). "Epistemic leverage" ≈ $0.7–1.0M to move a market 5pp and get cited. Direction is market → news, the reverse of the thesis. — [arXiv](https://arxiv.org/abs/2609.06005)
- **Krause, "Market Efficiency in Prediction Markets: A Multi-Event Analysis of Kalshi Fed Policy Decision Contracts," SSRN 7442661** [S]. Eight settled Kalshi Fed contracts, Sep 2025–Jul 2026; arbitrage spread narrowed from ≈+5.24¢ to −0.33¢; differs between 2025 cutting and 2026 holding cycles. — [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7442661)
- "Exploring decentralized prediction markets: Accuracy, skill, and bias on Polymarket" (SSRN 5910522, 2025) and "Prediction market accuracy: Crowd wisdom or informed minority?" (SSRN 6617059) — appear only in reference lists [S]; findings not checked.

**Who trades / profits / manipulation**
- **Akey, Grégoire, Harvie & Martineau, "Who Wins and Who Loses in Prediction Markets? Evidence from Polymarket," SSRN 6443103 (Mar 2026); CEPR DP21615** [S]. Top 1% of profitable users capture 76.5% of profits on $67B volume (another version: 84% on >$20B, 70M trades — versions differ); ~69% of users lose; top 0.1% capture 51.2% of gains. Winners supply liquidity via limit orders; losers take liquidity via market orders. Modest persistence; insider trading unlikely to explain top winners. — [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6443103); [CEPR DP21615](https://cepr.org/publications/dp21615); [Tokyo CARF PDF](https://www.carf.e.u-tokyo.ac.jp/wp/wp-content/uploads/2026/06/260714_polymarket.pdf)
- **Sirolly, Ma, Kanoria & Sethi (Columbia), "Network-Based Detection of Wash Trading"** (press Nov 2025) [S]. >2 years of Polymarket on-chain data; detects near-closed clusters of colluding counterparties; ≈25% of historical volume flagged as wash; peaked near 60% (Dec 2024 per abstract; some press says Jul 2024 — conflicting); by category 45% sports, 17% elections, 12% politics, 3% crypto (press). Likely motive: airdrop/ranking farming. Not peer-reviewed. — [Columbia Business School](https://business.columbia.edu/faculty/research/network-based-detection-wash-trading); [CoinDesk](https://www.coindesk.com/markets/2025/11/07/polymarket-s-trading-volume-may-be-25-fake-columbia-study-finds); [Decrypt](https://decrypt.co/347842/columbia-study-25-polymarket-volume-wash-trading)
- 2024 election "whale" (French trader "Théo", ~$30M+ Trump bets) — [U]; not researched in this run.

**Event contracts vs underlying/derivatives markets**
- **BMLL (Oct 28, 2026), "When Kalshi and Fed funds futures disagree"** [V] (practitioner analysis, not peer-reviewed). 12 FOMC meetings May 2025–Sep 2026, L1–L3 data Kalshi vs CME. Ten days before July/Sep 2026 meetings, futures implied more tightening than Kalshi on every day (median gaps 2.88bp, 1.68bp); gaps largely closed 20 min after the decision. Around the 11 Sep 2026 CPI release futures moved ~0.6s before Kalshi; to reach 2bp, futures 2.3s vs Kalshi 10.4s; by 30s both repriced ~4.9bp. Displayed depth ≈ $2.5M/bp futures vs $17.5k Kalshi (~140:1). Toy hedged strategy: +$3,944 (July) and +$791 (Sep) net of fees; author flags 2-meeting sample. — [BMLL](https://www.bmlltech.com/news/market-insight/when-kalshi-and-fed-funds-futures-disagree)
- **Lee, Lee & Lee, "Cryptocurrency Prediction Markets through the Derivatives Lens: Evidence from Kalshi and Polymarket," SSRN 6748186; International Review of Financial Analysis (2026)** [S]. 113,338 BTC/ETH contracts treated as cash-or-nothing digitals; implied variance > realized across all series (positive VRP); Polymarket VRP ~16× Kalshi's (attributed to forward-start design); both venues systematically underconfident, Polymarket more distorted. — [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6748186); [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S1057521926003601)
- **"Do Prediction Markets Match Option Prices? Bitcoin Threshold Evidence from Binance and Polymarket," arXiv 2606.19517 (2026)** [S]. Polymarket BTC threshold prices vs Binance call-implied probabilities; gap largest when option-implied probability is low and expiry far — consistent with speculative longshot demand. — [arXiv PDF](https://arxiv.org/pdf/2606.19517)
- **"Implied Odds" project (GitHub, tavelarocque)** [S; not peer-reviewed]. Kalshi S&P 500 / Nasdaq-100 range contracts vs SPX/NDX option-implied probabilities; claims Kalshi S&P daily range contracts well calibrated over 1,129 trading days; argues option VRP makes options the biased side when they disagree. — [GitHub](https://github.com/tavelarocque/implied-odds-research)
- Other 2026 arXiv items seen only as titles [S]: "The Shape of Macroeconomic Beliefs" (2606.30040); "When Certainty Is Not Worth It: Capital Lock-Up and Settlement Discounting in Prediction Markets" (2605.31431); "Toward Black Scholes for Prediction Markets: A Unified Kernel and Market Maker's Handbook" (2510.15205); "Public Opinion as an Option…" (2609.14267). — [arXiv 2605.31431](https://arxiv.org/pdf/2605.31431); [arXiv 2510.15205](https://arxiv.org/pdf/2510.15205)
- Public dataset: Jon Becker's "prediction-market-analysis" repo claims the largest public Polymarket + Kalshi trade dataset. — [GitHub](https://github.com/jon-becker/prediction-market-analysis) [S]

### Inferences
- The Polymarket FLB evidence (longshots <10¢ losing ~19¢/$) plus underconfidence findings give a ready explanation for the thesis' touch-contract drift: touch contracts are mostly longshots and should drift down if overpriced. The thesis should test whether its "drift" is just FLB by conditioning on price bucket (and grouping by parent event per Cardozo & Rivero-Wildemauwe).
- The capital-lock-up paper (2605.31431) and Page & Clemen's horizon effect suggest the thesis should control for time-to-expiry in any drift/return regression.
- BMLL's 0.6s–8s lag on Kalshi vs futures at macro releases is the best current quantitative benchmark for "event contracts follow the deep market." The thesis' ~58% same-day pass-through is a much larger and slower inefficiency, plausibly because single-stock ladders are ~$0.05M/day vs Kalshi Fed contracts with tens of millions of contracts per month.
- Wash-trading (~25% of volume; heavy in sports) means volume-based liquidity measures on Polymarket are inflated; the thesis' "volume term looks tautological" observation is consistent with volume being a poor liquidity proxy.

### Gaps
- No verified paper on 2024 election whales/manipulation found in this run.
- Krause (SSRN 7442661), Akey et al., and Lee et al. findings rest on snippets/press, not the full PDFs.

---

## Q3. Prediction markets on stock prices / company outcomes and links to options

### Takeaway
I found no verified academic paper on Polymarket/Kalshi single-stock price ladders, "touch" contracts, or earnings/KPI contracts vs equity options. Closest precedents: crypto threshold contracts vs crypto options (option-implied comparisons, VRP, FLB in low-probability/long-expiry contracts) and a non-peer-reviewed Kalshi index-vs-SPX comparison. This is the clearest open space for the thesis.

### Cited Findings
- Crypto digitals: positive VRP, underconfidence, Polymarket more distorted than Kalshi — [SSRN 6748186](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6748186) [S]
- BTC thresholds: Polymarket–option gap largest at low implied probability and long expiry — [arXiv 2606.19517](https://arxiv.org/pdf/2606.19517) [S]
- Kalshi S&P daily contracts settle on official close; structured as "close above strike" binaries — [masterpredictionmarkets](https://masterpredictionmarkets.com/blog/kalshi-spx-trading/) [S, practitioner blog]
- Kalshi index ranges vs SPX/NDX options: calibrated over 1,129 days (non-peer-reviewed) — [GitHub](https://github.com/tavelarocque/implied-odds-research) [S]
- A 2026 arXiv appendix lists a paper on "prediction-market measures of earnings expectations" — title/authors not recovered [S/unverified].
- Classic precedent for option-implied binary probabilities: Breeden & Litzenberger (1978) risk-neutral density from call spreads [U]. A digital "close above K" equals −∂C/∂K under risk neutrality; a "touch K" (one-touch) is roughly 2× the digital under driftless GBM via the reflection principle [U, standard result].

### Inferences
- A thesis contribution: first study of single-stock prediction-market ladders against (a) the stock's own news and returns and (b) option-implied digital/touch probabilities. The reflection-principle "touch ≈ 2 × terminal digital" gives a no-arbitrage-style cross-check the thesis can test within Polymarket ladders (touch vs close-above at same K, T) without options data; a systematic touch premium above that ratio would be a clean overpricing measure.
- The ~58% pass-through is interpretable as a "beta" of the Polymarket implied move on the stock's standardized move; option-implied digitals would give the efficient benchmark (pass-through = 1 for the digital delta).

### Gaps
- No verified study of Polymarket/Kalshi company-earnings or KPI contracts. A targeted SSRN search for "earnings" + "Kalshi" is recommended.

---

## Q4. Microstructure of thin binary markets (bounce, staleness, tick size near 0/1, CLOB vs AMM/LMSR, non-trading)

### Takeaway
Recent evidence shows profits flow to limit-order liquidity providers, depth on event exchanges is two orders of magnitude below the reference market, and Polymarket volume is inflated by wash trading. Theory for AMMs (Hanson's LMSR) is classic; I did not verify specific papers on tick-size or staleness treatment in Polymarket's CLOB in this run.

### Cited Findings
- Winners supply liquidity via limit orders; losers take via market orders — [SSRN 6443103](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6443103) [S]
- Kalshi depth ≈ $17.5k/bp vs $2.5M/bp in fed funds futures; Kalshi reprices 2bp in 10.4s vs 2.3s — [BMLL](https://www.bmlltech.com/news/market-insight/when-kalshi-and-fed-funds-futures-disagree) [V]
- Kalshi liquidity thinner than futures; wide spreads and price impact for large orders — [clik trading education](https://www.cliktradingeducation.co.uk/learning-centre/kalshi-prediction-markets) [S, low-quality source]
- Kalshi fee ≈ 7% of profit on winning trades (approximate, practitioner claim) — [marketmath.io](https://marketmath.io/blog/event-contract-vs-options) [S]
- Polymarket wash trading ≈25% of volume — [Columbia](https://business.columbia.edu/faculty/research/network-based-detection-wash-trading) [S]
- Dislocation definition usable as a liquidity-shock filter: ≥5pp move with concentrated one-sided flow — [arXiv 2609.06005](https://arxiv.org/abs/2609.06005) [V-abs]
- Hanson, "Combinatorial Information Market Design," Information Systems Frontiers 5(1): 107–119 (2003) and "Logarithmic Market Scoring Rules for Modular Combinatorial Information Aggregation," Journal of Prediction Markets 1(1): 3–15 (2007) — LMSR cost function C(q)=b·log Σ exp(q_i/b), bounded loss b·log n, liquidity parameter b [U].
- Roll (1984) bid-ask bounce covariance estimator; Lesmond-Ogden-Trzcinka (1999) zero-return liquidity measure; Scholes–Williams (1977) / Dimson (1979) nonsynchronous-trading betas [U, standard references to use for staleness].
- "Toward Black Scholes for Prediction Markets: A Unified Kernel and Market Maker's Handbook" (arXiv 2510.15205) — logit-space kernel for market-making binaries [S, title only]. — [arXiv](https://arxiv.org/pdf/2510.15205)

### Inferences
- With ~$0.05M/day across 61 companies, most contract-days have no trade; using last trade price creates stale-price autocorrelation that mechanically produces both partial same-day pass-through and next-day "drift." The thesis should use (a) mid-quotes if order-book snapshots exist, (b) Dimson-style summed lag betas (same-day + next-day pass-through), and (c) restrict to contract-days with trades at both window ends; report pass-through under each.
- Near 0/1, the 1¢ tick is enormous in log-odds (logit(0.01)→logit(0.02) ≈ 0.70); the thesis' clipping at (0.001, 0.999) and log-odds modelling should include a price-bucket filter (e.g., 5¢–95¢) as robustness, since bounce in log-odds is largest there.

### Gaps
- No verified paper specifically on Polymarket CLOB tick size, spread, or stale-quote handling. Hanson, Roll, Dimson citations unverified in this run.

---

## Q5. Methodological precedents for small-T designs

### Takeaway
Recent Polymarket papers get power from many events/contracts rather than many days: pooled contract-level panels with event-clustered inference, permutation tests, matched baselines, ladder-level aggregation, and explicit noise decomposition. These map directly onto a 34–61-day, 61-company design.

### Cited Findings
- Event study with matched baseline + permutation tests (p=0.001) on 44,976 events; robustness with binary and Poisson outcomes — [Ibrahim & Zaki](https://arxiv.org/abs/2609.06005) [V-abs]
- Market- and event-clustered bootstraps; Bayesian measurement-error model propagating first-stage noise; finds ~half of raw cross-cell variation is noise — [Le 2026](https://arxiv.org/abs/2602.19520) [V-abs]
- Treat a deadline ladder as one forecast; exact decomposition of log score into occurrence vs timing — [Fan, Sun & Zhao](https://arxiv.org/abs/2610.36639) [V-abs]
- Grouping contracts by parent event flips the sign of longshot returns (−6.3¢ equal-weighted vs +4.1¢ grouped) — [Cardozo & Rivero-Wildemauwe](https://arxiv.org/abs/2609.12878) [V-abs]
- Clean-identification with few events: 53 goals just before half-time — [NYUAD WP summarizing Croxson & Reade](https://nyuad.nyu.edu/content/dam/nyuad/academics/divisions/social-science/working-papers/2020/0058.pdf) [S]
- BMLL explicitly caveats a two-meeting sample for its strategy P&L — [BMLL](https://www.bmlltech.com/news/market-insight/when-kalshi-and-fed-funds-futures-disagree) [V]

### Inferences
- For the thesis: cluster by date (common shocks across 61 firms on a day) and by parent ladder; use wild-cluster bootstrap with few clusters (34–61 dates); use permutation (shuffle news shocks across firms within day) to get exact-ish p-values for the Sharpe/predictive tests; aggregate a ladder into one implied distribution per firm-day (as in Fan et al.) to avoid counting correlated strikes as independent observations.
- A Sharpe of −0.14/day over ~50 days has SE ≈ 1/√50 ≈ 0.14, so the test can only reject |SR| ≳ 0.28/day; reporting minimum detectable effect is standard and defensible.

### Gaps
- Classic event-study references (MacKinlay 1997 JEL; Kolari–Pynnönen cross-correlation adjustment) not verified in this run [U].

---

## Q6. Regulatory and market-size context 2024–2026

### Takeaway
Since Kalshi's Sep 2024 court win and the CFTC dropping its appeal (May 2025), US-regulated event contracts have scaled massively; Polymarket re-entered the US via its $112M QCEX acquisition (Jul 2025) and CFTC staff relief (Sep 2025). Third-party trackers put total prediction-market volume at roughly $140B+ per 30 days in late 2026, with Kalshi dominant — but trackers disagree substantially.

### Cited Findings
- Sep 2024: Judge Jia Cobb (D.D.C.) ruled for Kalshi on election contracts; D.C. Circuit (Judge Millett) refused a stay pending appeal; CFTC moved to drop its appeal May 5, 2025, granted days later — [SBC Americas](https://sbcamericas.com/2025/05/08/cftc-kalshi-election-case-dismissed/); [Law360](https://law360.com/articles/2335808); [The Block](https://www.theblock.co/post/319206/federal-court-clears-kalshi-to-list-election-betting-contracts-denies-cftcs-motion)
- Jul 2025: Polymarket acquired QCEX (CFTC-licensed DCM + clearinghouse) for $112M — [SiGMA](https://sigma.world/news/polymarket-acquires-qcex-112m-deal-re-enter-us-market/)
- Sep 3, 2025: CFTC staff no-action relief (swap data reporting/recordkeeping) for QCEX event contracts; CEO said US launch cleared — [Bloomberg](https://www.bloomberg.com/news/articles/2025-09-03/polymarket-passes-regulatory-hurdles-for-us-launch-ceo-says); [The Block](https://www.theblock.co/amp/post/369377/polymarket-can-go-live-in-the-us-following-cftc-ruling-ceo-says)
- Later approval for intermediated (FCM/broker) trading, dated Nov 2025 by one source — [crypto.news](https://crypto.news/polymarket-secures-u-s-return-with-cftc-greenlight/) [S]
- June 2026 record month driven by the World Cup: Kalshi >$30B (estimates $30–31.5B), Polymarket international ≈$10.8B, Polymarket US >$3.5B (vs $1.77B in May) — [CNBC, Jul 4 2026](https://www.cnbc.com/2026/07/04/2026-fifa-world-cup-boosts-prediction-market-volumes.html) [S]
- 30 days to Nov 27, 2026: total ≈$143B; Kalshi ≈$121B (84.8%), Polymarket ≈$21.7B (US $16.6B, intl $5.1B) — [DeFi Rate tracker](https://defirate.com/prediction-markets/volume/) [S]; another tracker ≈$145.7B with Kalshi ~76% — [The Block data](https://www.theblock.co/data/decentralized-finance/prediction-markets/polymarket-and-kalshi-volume-monthly) [S]
  - **Conflict:** another source says Kalshi's October 2026 volume was $16.9B, 2.8× Polymarket's combined $6.1B — [MetaMask](https://metamask.com/news/kalshi-vs-polymarket) [S]. $16.9B/month is inconsistent with ~$121B/30 days; likely notional-vs-contract or dollar-vs-premium counting differences. Do not quote one figure without stating the tracker and definition.
- Kalshi Fed contracts: 30-day pre-meeting turnover 25.7M (Jun), 61.5M (Jul), 93.4M (Sep 2026) contracts — [BMLL](https://www.bmlltech.com/news/market-insight/when-kalshi-and-fed-funds-futures-disagree) [V]

### Inferences
- The scale argument: aggregate volume is very large, but it is concentrated in sports/macro/politics; the thesis' 61-company total of ~$0.05M/day is a vanishing share, so "stock-linked event contracts are thin and inefficient" is itself a finding with regulatory relevance (CFTC is approving equity-linked event contracts whose price discovery is weak).

### Gaps
- No CFTC primary release fetched; no reliable figure for Polymarket company/stock-category volume; 2026 state-level litigation over sports contracts not researched.
