# Finance and Econometrics Anchors for the News-Shock / Polymarket Thesis

Verification legend:
- **[V-text]**: I read the primary paper's text this session and quote or paraphrase it.
- **[V-meta]**: Bibliographic details checked against a primary index page (RePEc/IDEAS, journal, SSRN, publisher), but the full text was not read this session.
- **[M]**: The citation and equations come from memory (standard textbook material). Check them against the journal page before the thesis cites them.

Notation used throughout: p = contract price, τ = time to expiry, Δt = horizon (24h), S = stock price, K = strike, σ = stock vol, ξ = Δ[Φ⁻¹(p)·√τ]/√Δt (the thesis's standardized move).

---

## Q1. Price discovery across two markets (stock vs. Polymarket contract)

### Takeaway
The standard toolkit is a VECM on two cointegrated log prices of the *same* efficient price, followed by Hasbrouck IS, Gonzalo–Granger CS and Putniņš/Yan–Zivot ILS. A digital contract is not a price of S, so the thesis first has to map p into a contract-implied stock price, Ŝ = K·exp(σ√τ·Φ⁻¹(p) − (r−σ²/2)τ). Only then are (ln S, ln Ŝ) plausibly cointegrated with vector (1, −1). The options-vs-stock literature (Chakravarty–Gulen–Mayhew 2004: options carry about 17–18% of price discovery) is the closest template. Prediction-market price discovery papers so far study venue against venue (Polymarket vs. Kalshi). I found none that measures a prediction market against its underlying stock.

### Cited Findings

**Core model (common to all metrics)** [M]
- Two log prices p₁ₜ, p₂ₜ that share one random-walk efficient price mₜ: pᵢₜ = mₜ + sᵢₜ, with sᵢₜ stationary. The VECM is
  Δpₜ = α β′ pₜ₋₁ + Σⱼ Γⱼ Δpₜ₋ⱼ + eₜ, β = (1, −1)′, Var(eₜ) = Ω.
  Its VMA form is Δpₜ = Ψ(L) eₜ, and the long-run impact matrix Ψ(1) has identical rows ψ = (ψ₁, ψ₂), with ψ ∝ α⊥′ (Johansen/Granger representation).
- **Hasbrouck (1995) information share** [M]: Hasbrouck, J., "One Security, Many Markets: Determining the Contributions to Price Discovery," *Journal of Finance* 50(4), 1175–1199.
  ISᵢ = ([ψ F]ᵢ)² / (ψ Ω ψ′), where F is the lower-triangular Cholesky factor of Ω. ISᵢ depends on ordering, so report the upper bound (series i first) and the lower bound (i last). The bounds widen as corr(e₁, e₂) rises, which happens at coarse sampling frequencies.
- **Gonzalo–Granger (1995) component share** [M]: Gonzalo, J. & Granger, C.W.J., "Estimation of Common Long-Memory Components in Cointegrated Systems," *Journal of Business & Economic Statistics* 13(1), 27–35. Harris–McInish–Wood brought it to price discovery.
  CS₁ = α₂⊥/(α₁⊥ + α₂⊥) = α₂/(α₂ − α₁), CS₂ = 1 − CS₁. It uses only the error-correction speeds, ignores Ω, and is unique (no ordering issue).
- **Putniņš (2013)** [V-meta]: Putniņš, T.J., "What do price discovery metrics really measure?", *Journal of Empirical Finance* 23, 68–83, DOI 10.1016/j.jempfin.2013.05.004. Its simulations show IS and CS "are only consistent with [leadership] if the price series have equal levels of noise". When noise differs, the two metrics mix leadership with relative noise avoidance. The proposed **information leadership share (ILS)** is robust to noise differences. Applying the metrics to four published studies, the choice of metric materially changes the conclusions. — [EconPapers](https://econpapers.repec.org/RePEc:eee:empfin:v:23:y:2013:i:c:p:68-83); [Edinburgh portal](https://www.research.ed.ac.uk/en/publications/what-do-price-discovery-metrics-really-measure/); [UTS WP PDF](https://opus.cloud1.lib.uts.edu.au/bitstream/10453/27707/3/Price%20discovery%20metric%20simulations%2020130506%20FINAL.pdf)
- **Yan & Zivot (2010)** [V-meta]: Yan, B. & Zivot, E., "A structural analysis of price discovery measures," *Journal of Financial Markets* 13(1), 1–19. In a structural cointegration model, IS and CS both reflect relative avoidance of noise and liquidity shocks, and only IS carries information on price-discovery dynamics. — [IDEAS](https://ideas.repec.org/a/eee/finmar/v13y2010i1p1-19.html); [Zivot WP PDF](https://faculty.washington.edu/ezivot/research/structuralanalysispdmeasures.pdf)
- **ILS / IL formula** [M, standard form from Yan–Zivot (2010) and Putniņš (2013); check exponents against the paper]:
  ILₛ₁ = | (IS₁/IS₂)·(CS₂/CS₁) |, ILₛ₂ = | (IS₂/IS₁)·(CS₁/CS₂) |, and ILS₁ = IL₁/(IL₁ + IL₂).
  The intuition: IS loads on both leadership and noise, CS loads mainly on noise, so their ratio cancels the noise component.
- **Options vs. stock** [V-meta]: Chakravarty, S., Gulen, H. & Mayhew, S. (2004), "Informed Trading in Stock and Option Markets," *Journal of Finance* 59(3), 1235–1257. A modified Hasbrouck IS puts the options-market share at about 17% (some summaries say about 18%). The share varies with moneyness and relates to relative volume, spreads and stock volatility. Their mapping converts the option quote into an implied stock price through an implied-vol/BS inversion, the same move the thesis needs for digital contracts. — [Library record](https://katalog.lib.cas.cz/KNAV/EdsRecord/edsjsr,edsjsr.3694735); [NBER w10925 (related)](https://nber.org/system/files/working_papers/w10925/w10925.pdf) [the w10925 link is unverified as being this paper]
- Later work on options-stock discovery: "Informed Trading in the Stock Market and Option-Price Discovery," *JFQA* (2020/21, S0022109020000629). Summary only, not read. — [Cambridge PDF](https://cambridge.org/core/services/aop-cambridge-core/content/view/1D270F7222D4E930FFDCACB080A312AA/S0022109020000629a.pdf/informed-trading-in-the-stock-market-and-option-price-discovery.pdf)
- **Prediction markets, venue vs. venue** [V-meta, abstract-level via search snippet; the SSRN page returned 403]: Ng, H., Peng, L., Tao, Y. & Zhou, D., "Price Discovery and Trading in Modern Prediction Markets," SSRN 5331995. Around the 2024 election, Polymarket led Kalshi. Over 2023–2026 matched markets, discovery runs both ways: Kalshi leads in sports, Polymarket in politics and entertainment. — [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5331995)
- A political-markets price-discovery paper (author unconfirmed) reports Polymarket 44% and Kalshi 41% of price discovery. — [Bogazici PDF](https://web.bogazici.edu.tr/torul/pridis.pdf) [unverified authorship and venue]

### Inferences
- **Mapping recipe for a "closes above K at T" contract.** Under BS, p = Φ(d₂) with d₂ = [ln(S/K) + (r − σ²/2)τ]/(σ√τ). Invert: ln Ŝₜ = ln K + σ√τ·Φ⁻¹(pₜ) − (r − σ²/2)τ. Then Δ[Φ⁻¹(p)√τ] ≈ Δln S/σ, so ξ ≈ Δln S/(σ√Δt), which is exactly the thesis's standardization. The thesis's "58% pass-through" is a regression slope of ξ_PM on ξ_stock. It is a cousin of CS/IS, but it is not a price-discovery share because it does not condition on lags.
- σ is a nuisance parameter. Taking it from the same-day option IV (or realized vol) and holding it fixed within the day keeps the map monotone. Errors in σ scale the efficient-price innovation and enter as a common factor, so they bias IS less than CS. That is a conjecture to check by simulation.
- **Ladder pooling**: several strikes K₁…K_J on the same (company, T) each give an Ŝ_j. Averaging them (weighted by vega-like ∂p/∂ln S = φ(d₂)/(σ√τ)) before the VECM reduces microstructure noise, because the strikes nearest the money carry the most information about S.
- **Thin trading**: IS needs synchronous sampling. At about $0.05M/day, last-trade prices on a 1-minute grid will be stale most of the time, which pushes Ω towards diagonal and Polymarket's α toward 0. The likely outcome is IS_stock ≈ 1 by construction. Putniņš's point (unequal noise distorts IS/CS) applies strongly here, so ILS is the metric to headline, with IS bounds as a robustness check. Use quote midpoints if the CLOB book history exists. Otherwise use a staleness-aware grid such as refresh-time sampling (the Barndorff-Nielsen et al. refresh-time idea, [M]).
- With about 230 company-days, estimate the VECM per company-day on an intraday grid, then report the cross-sectional distribution of ILS, the median, and a cluster-bootstrap CI by company.
- **Touch contracts** need a different map. With zero drift in ln S, the reflection principle gives P(touch K > S before T) = 2Φ(−ln(K/S)/(σ√τ)), so the right inversion is Φ⁻¹(p/2), not Φ⁻¹(p). Using Φ⁻¹(p) on touch ladders is a mis-specified nonlinear transform. That could account for part of the ±0.27 drift, along with the absorbing barrier: conditional on surviving, prices drift. This is my inference and has not been tested.

### Gaps
- No paper found that computes IS/CS/ILS between a prediction-market contract and the underlying stock or index. That is a genuine novelty opening, but it rests on a search that covered only one extended query.
- The exact ILS exponent form (squared vs. unsquared ratio) was not confirmed from Putniņš's or Yan–Zivot's text.
- Hasbrouck (1995) and Gonzalo–Granger (1995) pages were not fetched this session ([M]).

---

## Q2. Belief-movement tests (Augenblick & Rabin)

### Takeaway
For a Bayesian (a martingale belief), expected squared movement equals expected reduction in p(1−p). The test is a t-test on the per-step difference, valid under a martingale CLT once total movement is at least 3. On Betfair in-play sports the normalized statistic is 1.046, and 1.012 after dropping tiny trades, so the market is close to Bayesian. The thesis can apply it directly to 24h Polymarket price changes. Augenblick & Lazarus extend it to risk-neutral (option-implied) beliefs, which is the version the thesis needs.

### Cited Findings
- Citation [V-text, with the journal from search metadata]: Augenblick, N. & Rabin, M., "Belief Movement, Uncertainty Reduction, and Rational Updating," *Quarterly Journal of Economics* 136(2), 2021, 933–985 [volume/issue/pages from memory; the authors' Oct/Nov 2020 version is marked "forthcoming QJE"]. — [Authors' PDF](https://faculty.haas.berkeley.edu/ned/AugenblickRabin_MovementUncertainty.pdf); [Harvard version "forthcoming QJE"](https://scholar.harvard.edu/files/rabin/files/augenblick_rabin_movement_uncertainty_this_version_october_2020_forthcoming_quarterly_journal_of_economics.pdf); [ResearchGate record](https://www.researchgate.net/publication/349072912_Belief_Movement_Uncertainty_Reduction_and_Rational_Updating)
- **Definitions** [V-text]: uncertainty is πₜ(1−πₜ). Uncertainty reduction r_{t1,t2} = π_{t1}(1−π_{t1}) − π_{t2}(1−π_{t2}). Movement m_{t1,t2} = Σ_{τ=t1}^{t2−1} (π_{τ+1} − π_τ)². Bayesian ⇒ E[m] = E[r]. The one-period excess movement is m − r = (2πₜ − 1)(πₜ − πₜ₊₁), which has mean zero under the martingale null. — [PDF](https://faculty.haas.berkeley.edu/ned/AugenblickRabin_MovementUncertainty.pdf)
- **Test statistic** [V-text]: with n one-period observations i,
  X = m̄ − r̄, Z = (√n / s)(m̄ − r̄) → N(0,1), s = √[(1/n) Σᵢ (mᵢ − rᵢ − (m̄ − r̄))²].
  The asymptotics come from the martingale CLT (Hall & Heyde 1980, Thm 3.3). Normalized: X_norm = m̄ / r̄ = X/r̄ + 1, with expectation 1 under the null. The authors recommend reporting X, X_norm and Z. — same PDF
- **Small-sample rule** [V-text]: a count-based CLT rule fails because belief moves on [0,1] are not scale-invariant; their example has T−1 tiny negative excess movements that falsely reject. In simulations over more than 300,000 null mixtures, the normal approximation is adequate once **total movement Σm ≥ 3** (rejection rates under 10% for 97% of mixtures at that threshold). At total movement 1 the figure is 90% of mixtures. — same PDF, fn. 16
- **Measurement error** [V-text]: under their noise model, X_norm rises only modestly with moderate noise (1, 1.001, 1.006, 1.022, 1.084 as noise grows), but very large error biases it upward. They reject a separate normalized Z because the sample variance of r is biased. — same PDF
- **Betfair application** [V-text]: transaction data from 2006–2014, in-play only, major sports (soccer, NFL, MLB, NBA, NHL), the match-winner contract, the selection whose first odds are closest to 0.5, first trade per minute. That gives 7,422,530 belief observations over 286,257 events, total movement 61,382. Results: X = 0.00036, Z = 19.55, X_norm = **1.046**. Dropping trades below 1% of average volume gives **1.012**. By sport after the filter: soccer 1.01, NFL 1.16, MLB 1.02, NBA 0.99, NHL 1.04. At 5% and 10% volume filters it falls to 1.007 and 1.004. Their conclusion: market prices "are reasonably close to satisfying the relationship … at least on average". Small trades add volatility. Standard errors are heteroskedasticity-robust. They treat the test as a joint test that price = belief and belief is Bayesian. — same PDF, §5.3, Table 3
- Other columns of Table 3 [V-text]: individual forecasters (Good Judgment-type panel) X_norm = 1.20, Z = 4.22. FanGraphs baseball algorithm X_norm = 0.931. — same PDF
- **Follow-ups (2021–2026)**:
  - Augenblick, N. & Lazarus, E., "Excess Movement in Option-Implied Beliefs," SSRN 5092905 (posted 21 Mar 2025). The paper bounds risk-neutral belief movement under a general assumption on the SDF, with no knowledge of the objective distribution needed. In index options the bounds are "routinely violated", which implies excess index volatility. [V-meta] — [OptionMetrics research page](https://optionmetrics.com/research/n-augenblick-e-lazarus-excess-movement-in-option-implied-beliefs/). A search snippet says *Journal of Finance* 2026 [unverified].
  - Augenblick & Lazarus, "A New Test of Excess Movement in Asset Prices" (slides, Sept 2022). [V-meta] — [slides](https://ebenlazarus.github.io/EM_slides_0922.pdf)
  - Uses on labor-market belief updating ([Brown, JobSearchLearning](https://sebastiannbrown.github.io/files/JobSearchLearning.pdf)) and on LLM belief dynamics ([arXiv 2609.33061](https://arxiv.org/html/2609.33061)). [V-meta, search snippets only]

### Inferences
- **Direct application**: set πₜ = Polymarket price at the 24h grid points, i = (contract, day). Compute X, X_norm and Z, with SEs clustered by company and date (two-way clustering, as A&R did for individuals). The stream need not resolve, because each one-period term has mean zero under the martingale null.
- **Feasibility check**: total movement Σ(Δp)² over about 230 company-days. If the typical daily |Δp| is about 0.05, total movement is about 0.6, below A&R's threshold of 3. In that case pool all ladder rungs and all contracts, or use intraday steps (more steps raise total movement only if the extra moves are real, and microstructure noise inflates X_norm). Report the total-movement number explicitly.
- **Link to the thesis's ξ**: the excess kurtosis of about 7 with a variance of about 1.02 says variance is calibrated on average but moves are lumpy. The A&R statistic is a second, scale-free check on whether movement exceeds information arrival. Use the stock-implied uncertainty reduction as the benchmark through Augenblick–Lazarus.
- **Risk-neutral caveat**: Polymarket prices are Q-probabilities with possible favourite-longshot bias, so the A&R null is a joint hypothesis. The Augenblick–Lazarus SDF bound is the principled fix.
- Expect thin-trade noise to push X_norm above 1 (A&R saw 1.046 shrink to 1.012 after removing small trades). Run the same small-trade filter.

### Gaps
- QJE volume/issue/pages (136(2), 933–985) come from memory. The OUP page fetch returned the wrong article.
- No 2021–2026 paper found that applies A&R specifically to Polymarket/Kalshi or to analyst/financial forecasts on prediction markets.
- The exact SDF assumption and the bound formula in Augenblick–Lazarus were not read.

---

## Q3. Subordinated / time-changed processes

### Takeaway
Clark (1973) models returns as Brownian motion run on a random "information" clock, with volume as the subordinator. Ané & Geman (2000) argue that the trade count is the better clock and that it restores near-normality. Murphy & Izzeldin's comment disputes how far that recovery goes. The thesis can test whether ξ becomes Gaussian once each move is rescaled by the trade count in its window.

### Cited Findings
- **Clark (1973)** [M]: Clark, P.K., "A Subordinated Stochastic Process Model with Finite Variance for Speculative Prices," *Econometrica* 41(1), 135–155. Model: X(t) = W(T(t)), so Δx | ΔT ~ N(0, σ²ΔT), with ΔT lognormal and proxied by volume. The result is a mixture of normals with finite variance and fat tails (kurtosis > 3).
- **Ané & Geman (2000)** [V-meta]: Ané, T. & Geman, H., "Order Flow, Transaction Clock, and Normality of Asset Returns," *Journal of Finance* 55(5), 2259–2284, DOI 10.1111/0022-1082.00286. Normality of returns can be recovered through a stochastic time change. The cumulative **number of trades** is a better clock than volume. They estimate the moments of the subordinator nonparametrically from the return characteristic function / moments. — [IDEAS](https://ideas.repec.org/a/bla/jfinan/v55y2000i5p2259-2284.html); [EconBiz](https://econbiz.de/Record/order-flow-transaction-clock-and-normality-of-asset-returns-an%C3%A9-thierry/10005334336)
- **Critique** [V-meta]: Murphy, A. & Izzeldin, M., "Order Flow, Transaction Clock, and Normality of Asset Returns: A Comment on Ané and Geman (2000)," WP 0512005 (2005). The A&G procedure cannot accurately recover the higher moments of the latent information flow. In their data, returns conditioned on the recentered trade count are not Gaussian. — [IDEAS](https://ideas.repec.org/p/wpa/wuwpfi/0512005.html); [PDF](https://www.lancaster.ac.uk/staff/izzeldin/AG.pdf)

### Inferences (test design for ξ)
- **Null under a trade clock**: ξᵢ | Nᵢ ~ N(0, c·Nᵢ/N̄), where Nᵢ is the trade count in the 24h window (or the trade count summed across ladder rungs). Two tests follow:
  1. **Variance-scaling regression**: ξᵢ² = a + b·(Nᵢ/N̄) + uᵢ. The Clark/A&G null is a = 0 and b ≈ 1. Use company-clustered SEs.
  2. **Normality after rescaling**: zᵢ = ξᵢ / √(Nᵢ/N̄). Compare the excess kurtosis of z with that of ξ (currently about 7). Use Jarque–Bera (unreliable at n < 100), Anderson–Darling or Shapiro–Wilk. Bootstrap the kurtosis CI by resampling company-days, because kurtosis has very large sampling variance at n of about 230.
  - Alternative clocks to compare, following A&G: dollar volume, trade count, and the number of distinct price changes.
  - A key thin-trading problem: Nᵢ = 0 days give ξ = 0 mechanically, an inflated point mass at zero that by itself raises kurtosis. Either drop them, model them as a separate "no-clock" state, or report the share of zero-trade windows.
  - Also try the realized-variance clock: ξᵢ/RVᵢ^{1/2}, using the contract's own intraday Φ⁻¹(p)√τ increments. This follows the Andersen–Bollerslev–Diebold–Ebens finding that RV-standardized returns are close to normal [M].
- The stock side is a natural control. Run the same test on the stock's standardized move with the stock's trade count. If the stock normalizes and Polymarket does not, the fat tails come from microstructure (stale and jumpy prices), not from news.

### Gaps
- Clark (1973) was not fetched ([M]).
- No paper found that applies subordination tests to prediction-market prices.

---

## Q4. Risk-neutral density from strikes; digitals; prediction-market ladders

### Takeaway
Breeden–Litzenberger gives f_Q(K) = e^{rτ} ∂²C/∂K², and a digital price is −e^{rτ}∂C/∂K = Q(S_T > K). So a Polymarket "closes above K" ladder is the risk-neutral survival function itself, and differencing adjacent rungs gives the density with no second derivative needed. With few strikes and noisy quotes, the standard tools are smoothing in implied-vol space (Shimko), smoothness-penalized or maximum-smoothness densities (Jackwerth–Rubinstein), kernel regression (Aït-Sahalia–Lo), plus monotonicity enforcement. Diercks, Katz & Wright build Kalshi densities exactly this way and find them well calibrated (PIT uniformity is not rejected for CPI or FOMC).

### Cited Findings
- **Breeden & Litzenberger (1978)** [M]: "Prices of State-Contingent Claims Implicit in Option Prices," *Journal of Business* 51(4), 621–651. C(K) = e^{−rτ}∫_K^∞ (s−K) f_Q(s) ds ⇒ ∂C/∂K = −e^{−rτ} Q(S_T > K), ∂²C/∂K² = e^{−rτ} f_Q(K). A cash-or-nothing digital paying $1 if S_T > K has price D(K) = −∂C/∂K = e^{−rτ}Q(S_T > K).
- **Shimko (1993)** [M]: "Bounds of Probability," *Risk* 6(4), 33–37. Fit a smooth (quadratic) function to implied vol in strike, convert back to prices, then differentiate, with lognormal tails appended.
- **Jackwerth & Rubinstein (1996)** [M]: "Recovering Probability Distributions from Option Prices," *Journal of Finance* 51(5), 1611–1631. They choose discrete probabilities q_j to minimize a smoothness penalty Σ(q_{j−1} − 2q_j + q_{j+1})² plus a fit penalty on squared pricing errors, subject to q_j ≥ 0, Σq_j = 1, and pricing the underlying.
- **Aït-Sahalia & Lo (1998)** [M]: "Nonparametric Estimation of State-Price Densities Implicit in Financial Asset Prices," *Journal of Finance* 53(2), 499–547. Nadaraya–Watson kernel regression of option prices (or IV) on (F/K, τ), then BL differentiation. The method needs a large cross-section, so it is not feasible with a handful of rungs.
- **Kalshi ladders (closest precedent)** [V-text]: Diercks, A.M. (Federal Reserve Board), Katz, J.D. (Northwestern) & Wright, J.H. (Johns Hopkins, NBER), "Kalshi and the Rise of Macro Markets," first version 22 Jul 2025, this version 20 Sep 2026 (presented at the ECB monetary policy conference, Oct 2026; also circulated as an NBER WP / FEDS 2026-010 [the numbers are not confirmed from the text]). — [ECB PDF](https://www.ecb.europa.eu/press/conferences/shared/pdf/20261005_monpolconf/Wright_paper.pdf); [FEDS listing](https://www.federalreserve.gov/econres/feds/files/2026010pap.pdf)
  - Construction: bin probability = P(> K_j) − P(> K_{j+1}) from last-traded "Yes" prices. Example: the 4.0 strike at $0.40 and the 4.25 strike at $0.22 give 18% on (4.0, 4.25]. A strike with no trades that day carries the last trade forward. When two strikes have equal prices (mostly in the tails, since prices sit in [0.01, 0.99]), the mass goes to the outcome closer to the mode.
  - "To mitigate tail-related distortions, we enforce monotonicity in the CDF by constructing the distribution outward from the mode toward the tails". Starting from the mode beats starting from one side. Refinements from bid-ask midpoints are "not necessary" for their accuracy results.
  - Point forecasts: the Kalshi median and mode beat the Bloomberg consensus on headline CPI MAE (0.063 vs 0.081, p < .10). Kalshi is never significantly worse (Diebold–Mariano). For the FOMC rate, Kalshi median/mode MAE is 0.000 vs 0.010 for fed funds futures (p < .05).
  - Density forecasts: predictive likelihood T⁻¹Σ ln fₜ(yₜ) is −0.0852 for Kalshi vs −0.0982 for fed funds futures (treated as two-point). The difference is not significant (Amisano–Giacomini).
  - PIT calibration: K = sup_r Ψ(r), C = ∫₀¹Ψ(r)²dr, Ψ(r) = T^{−1/2}(F̂(r) − r), with Rossi–Sekhposyan (2019) bootstrap p-values. Uniformity is borderline rejected only for unemployment and not rejected for CPI or the FOMC. "Overall these probability density functions appear to be well calibrated."
  - Comparators: fed funds futures need a binomial (two-outcome) assumption. SOFR options (since Jan 2020) give a fuller distribution but have a SOFR–EFFR basis and quarterly horizons. Fed-funds-futures options have not traded in recent years. A SOFR-options vs Kalshi 2025Q4 density comparison (Fig. A.12) favours Kalshi. Kalshi densities may have smaller risk premia, consistent with its retail base.

### Inferences
- For "close above K on T" ladders, p_j ≈ Q(S_T > K_j), ignoring discounting, since Polymarket pays at resolution and USDC earns roughly no carry. That gives a direct comparison: the Polymarket survival function against the option-implied Q(S_T > K) = −e^{rτ}∂C/∂K, computed from listed options with the same expiry. The difference ln[p_j/(1−p_j)] − ln[Q_opt/(1−Q_opt)] is a strike-by-strike mispricing that is clean to interpret. It also supplies the σ needed in Q1.
- With 3–8 rungs per ladder: (i) enforce monotonicity outward from the mode (Diercks–Katz–Wright); (ii) or fit a 2-parameter lognormal (or a 3-parameter mixture) to the rungs by weighted least squares in Φ⁻¹ space. If Φ⁻¹(p_j) is linear in ln K_j with slope −1/(σ√τ), the ladder is lognormal-consistent, and the residual curvature is a smile. That is a Shimko-style fit, cheap and robust with few strikes.
- Touch ladders give the first-passage distribution, not the terminal one. Under GBM the touch price ≈ 2×(digital price) for the same K (reflection). The ratio p_touch/p_close ≈ 2 is a cross-ladder consistency test where both ladders exist for the same company and expiry.

### Gaps
- BL 1978, Shimko 1993, JR 1996 and AL 1998 were not fetched ([M]).
- No paper found that compares Polymarket equity strike ladders with options-implied densities. A GitHub project reconstructs synthetic options from Kalshi crypto ladders ([repo](https://github.com/solas2529/synthetic-crypto-options-using-kalshi)), but it is not academic.

---

## Q5. Underreaction / slow diffusion / lead-lag across linked markets

### Takeaway
Hong–Stein (1999) explains momentum and underreaction through gradual diffusion of private information among newswatchers. Cohen–Frazzini (2008) show that returns of economically linked firms (customer to supplier) predict each other because investors are inattentive. DellaVigna–Pollet (2009) show that Friday earnings announcements get less immediate response and more drift. Together they predict that a less-attended market (Polymarket, low liquidity) should under-react to news and lag the stock. That fits the 58% pass-through and is the hypothesis to test with lagged ξ.

### Cited Findings
- **Hong & Stein (1999)** [M]: "A Unified Theory of Underreaction, Momentum Trading, and Overreaction in Asset Markets," *Journal of Finance* 54(6), 2143–2184. Newswatchers see private signals that diffuse gradually across the population, so prices underreact. Momentum traders condition on past price changes, which causes eventual overreaction.
- **Cohen & Frazzini (2008)** [M]: "Economic Links and Predictable Returns," *Journal of Finance* 63(4), 1977–2011. A long-short portfolio sorted on the customer's lagged monthly return earns about 1.5% per month [magnitude from memory]. The authors attribute this to limited attention.
- **DellaVigna & Pollet (2009)** [M]: "Investor Inattention and Friday Earnings Announcements," *Journal of Finance* 64(2), 709–749. Friday announcements show a 15% lower immediate response and a 70% higher delayed response [magnitudes from memory].
- Linked-market estimator [M]: the lead-lag regression r^{PM}_{t} = a + Σ_{k=0}^{K} b_k r^{S}_{t−k} + Σ_{k=1}^{K} c_k r^{PM}_{t−k} + e_t. Total pass-through is Σb_k. Underreaction shows up as b₀ < 1 together with b₁, b₂ > 0. The Q1 VECM nests this regression.

### Inferences
- Map onto the thesis: ξ^{PM}_{i,t+1} = a + b₀ ξ^{S}_{i,t} + b₁ ξ^{S}_{i,t−1} + γ·shock_{i,t} + e. Testing b₁ > 0, i.e. the stock leads Polymarket the next day, separates under-reaction (slow diffusion) from noise (b₀ < 1 with b₁ = 0, which is attenuation from measurement error in ξ^{PM}). This decomposition is the key thing the 58% number needs.
- Attenuation correction: if ξ^{PM} = ξ^{true} + noise, then b₀ is not biased by noise in the dependent variable. Noise in ξ^{S} (the regressor) would bias b₀ toward 0. So regress ξ^{PM} on ξ^{S}, not the reverse, and the 58% is then not attenuation-driven unless σ is mis-estimated.
- An attention proxy for heterogeneity: Polymarket volume, Friday/weekend news (the DellaVigna–Pollet analogue), and media coverage counts.

### Gaps
- None of the three papers was fetched this session. All bibliographic details are [M], so verify them on the JF pages.
- No paper found on lead-lag between prediction markets and equities.

---

## Q6. Small-sample Sharpe inference, multiple testing, pooled power

### Takeaway
With T = 61 daily observations, the SE of a daily Sharpe ratio is about √[(1 + SR²/2)/T] ≈ 0.13 under iid normality (Lo 2002), and it grows with fat tails and autocorrelation (Opdyke 2007, Mertens). The thesis's CI of [−0.41, 0.08] is in line with that. Ledoit–Wolf's studentized block bootstrap is the robust standard, though it has power problems at low T. With many specifications tried, Harvey–Liu–Zhu argue for t > 3 or a Bonferroni/Holm/BHY adjustment. Power comes from pooling across company-days (panel regression with clustered or Driscoll–Kraay SEs), not from a time-series Sharpe.

### Cited Findings
- **Lo (2002)** [M]: "The Statistics of Sharpe Ratios," *Financial Analysts Journal* 58(4), 36–52. Under iid returns, √T(SR̂ − SR) → N(0, 1 + SR²/2). Under serial correlation, use a GMM/HAC variance. Annualization is SR_q = η(q)·SR with η(q) = q/√[q + 2Σ_{k=1}^{q−1}(q−k)ρ_k] instead of √q.
- **Opdyke (2007)** [V-meta]: Opdyke, J.D., "Comparing Sharpe ratios: so where are the p-values?", *Journal of Asset Management* 8(5), 308–336. It derives an asymptotic SR variance under general (non-normal, serially correlated) returns, in the Mertens (2002) form for iid: Var(SR̂) ≈ (1/T)[1 + SR²/2 − γ₃·SR + (γ₄ − 3)/4·SR²] [formula from memory; γ₃ = skewness, γ₄ = kurtosis]. — [Springer PDF](https://link.springer.com/content/pdf/10.1057%2Fpalgrave.jam.2250084.pdf)
- **Ledoit & Wolf (2008)** [V-meta]: "Robust performance hypothesis testing with the Sharpe ratio," *Journal of Empirical Finance* 15(5), 850–859. Jobson–Korkie/Memmel is invalid under heavy tails or time-series dependence. They propose an HAC-based test and a **studentized circular block bootstrap** CI for the Sharpe difference: reject if 0 is outside the interval. — [IDEAS](https://ideas.repec.org/a/eee/empfin/v15y2008i5p850-859.html); [UZH PDF](https://uzh.ch/cmsssl/econ/dam/jcr:ffffffff-935a-b0d6-0000-00007214c2bc/jef_2008pdf.pdf)
- **Critique** [V-meta]: O'Connor, M. (2024), "Revisiting Hypothesis Testing with the Sharpe Ratio," *Econ Journal Watch*. The LW "robust" approach is problematic when observations are few, and power is often too low to be meaningful. — [PDF](https://econjwatch.org/file_download/1300/OConnorMar2024.pdf)
- **Harvey, Liu & Zhu (2016)** [M]: "…and the Cross-Section of Expected Returns," *Review of Financial Studies* 29(1), 5–68. Given more than 300 tested factors, they recommend a t-statistic hurdle of about 3.0 for new factors. They provide Bonferroni, Holm (FWER) and Benjamini–Hochberg–Yekutieli (FDR) adjusted thresholds.
- Related [M]: Bailey & López de Prado (2014), "The Deflated Sharpe Ratio," *Journal of Portfolio Management* 40(5). It adjusts SR significance for the number of trials N and for non-normality: DSR = Φ[(SR̂ − SR₀)√(T−1) / √(1 − γ₃SR̂ + (γ₄−1)/4·SR̂²)], with SR₀ the expected maximum SR across N null trials.

### Inferences
- **Power arithmetic** at T = 61, using SE ≈ 0.13 per day: detecting a true daily SR of 0.2 at 5% two-sided with 80% power needs (1.96 + 0.84)²/0.2² ≈ 196 days. Detecting daily SR = 0.1 needs about 784. The current sample cannot detect a plausible trading edge. Report the minimum detectable effect, (1.96 + 0.84)·SE ≈ 0.37 daily, rather than "no significance". The excess kurtosis of about 7 makes the Opdyke variance larger still.
- **Pooled panel test** (the main recommendation): estimate y_{i,t+1} = α + β·shock_{i,t} + FE + ε over all company-days (about 230). Cluster by company and by date (Cameron–Gelbach–Miller 2011 two-way clustering [M]). With only 12 to 61 clusters, use the wild cluster bootstrap (Cameron–Gelbach–Miller 2008, *REStat* 90(3) [M]) or Driscoll–Kraay HAC SEs. Fama–MacBeth by day is the alternative, but daily cross-sections of 1–12 firms are too thin for it.
- A Sharpe ratio on 61 days and a pooled slope on about 230 company-days test the same hypothesis. Report the slope's t-statistic as the primary test, with the Sharpe as an economic-magnitude translation.
- Multiple testing: the thesis has tried several reaction targets, panels and cuts (per the weeks 7–9 decisions). List the number of specifications tried and report Holm-adjusted p-values or a deflated Sharpe for the headline.

### Gaps
- Lo (2002), HLZ (2016) and Bailey–López de Prado (2014) were not fetched ([M]).
- The exact Opdyke formula was not read from the paper.
