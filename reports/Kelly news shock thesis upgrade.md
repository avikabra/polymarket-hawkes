# One ladder model turns the null into a finding

## The answer

The thesis should rest on one state-space model. The stock sets fair value at the contract's expiry date, every strike on a Polymarket ladder reads off one shared center μ_t, and μ_t closes a fixed share κ of its gap to fair value with each trade. A Kalman filter separates the true center from quote noise. The decisive number is κ per trade. If κ is below 1 once the filter models quote noise, the same-day pass-through of 0.58 [0.36, 0.77] is underreaction followed by catch-up. That fits the roughly 60% underreaction share in Didisheim, Kelly, Pourmohammadi & Tian (2026). If κ equals 1, the 0.58 is noise and the thesis is a careful, power-limited null.

The model itself earns about 9/10 for accuracy, sense, complexity, and organization. Its limit is coverage. It handles only strike-ladder contracts, which gives roughly 100–300 test event-days concentrated in about nine large companies. Earnings and KPI contracts fall outside it. The empirical result adds the rest. A filtered κ below 1 that closes the gap within a day lifts the whole thesis to 9/10. A κ of 1 earns 5–6/10, and so does a thesis that leads with the Sharpe ratio, because a money Sharpe of −0.14/day [−0.41, 0.08] over 61 days says more about sample size than about markets.

## The model

```
State:        μ_t = μ_{t−1} + κ_t·(x*_t − μ_{t−1}) + β·news_t + η_t
              x*_t = ln S_t − ½σ²τ_t        (fair forecast of ln S at expiry, under pricing probabilities)
              κ_t = 1 − (1 − κ)^{n_t}        (n_t = trade count; each trade closes a fixed share κ of the gap)
Observation:  Φ⁻¹(p_{i,t}) = (μ_t − ln K_i)/s_t + e_{i,t}   (every close-above strike; e = quote noise)
Estimation:   Kalman filter, maximum likelihood (state-space).
```

| Symbol | Plain reading |
|---|---|
| x*_t | Where the ladder should be centered: the stock's log price, minus the Itô term ½σ²τ_t, at the contract's expiry date. |
| μ_t | The ladder's true center, the one number that best explains all strike prices at once (the ladder-implied median of ln S_T). The filter estimates it. |
| s_t | The ladder's scale, σ√τ. With it, the observation line is the Black-Scholes digital price p = Φ(d₂). |
| κ | The share of its gap to fair value that the center closes with each trade. |
| n_t | The trade count in the interval. More trades close more of the gap: κ_t = 1 − (1 − κ)^{n_t}. |
| β | Any extra push from the news shock that the stock has not already priced. |
| η_t | The innovation in the center. Its variance grows with the day's trade count (scale ω²), so a day with no trades shows essentially no move. |
| e_{i,t} | Quote noise on each rung's last trade. |

Three cases cover the interpretation. κ = 1 with β = 0 describes a market that is efficient relative to the stock. κ < 1 describes a market that lags and then catches up, with quote noise already removed. κ near 0 describes a ladder that has little connection to the stock.

## Why the model changed

Fair value must sit at the contract's date. The center μ_t forecasts ln S at expiry, so comparing it with ln S_t omits the −½σ²τ_t Itô term. Without that term the gap carries a drift that grows with the time left, and the model would misread it as slowness. This is the same term the thesis already proves for ξ.

Measurement noise fakes catch-up. The center is estimated from noisy last trades. A noise shock that raises μ_{t−1} shrinks yesterday's gap and then partly reverses, which mechanically produces a positive coefficient on yesterday's gap even in an efficient market. A state-space model with a Kalman filter separates the true center from the quote noise. This is the most important fix because it protects the decisive test.

Adjustment runs on the trade clock. Polymarket moves only when someone trades, so κ cannot be constant across intervals. Setting κ_t = 1 − (1 − κ)^{n_t} puts speed and noise on one clock. This applies Clark's subordination to speed as well as to variance.

## How it serves Kelly's research program

Kelly's group shows that stocks absorb the unpredictable part of news slowly. The ladder model asks the same question in a market whose price is an explicit probability. The parent paper, "The Inefficient Pricing of News" (NBER w35093, April 2026, revised May 2026), purges LLM news embeddings of the part that JKP firm characteristics predict (roughly 8–10% of news variation). A long-short portfolio on the residual earns an out-of-sample Sharpe of about 3.1. The best of 132 JKP anomalies earns about 1.4. The residual portfolio still predicts returns when implementation is delayed by more than a year. The abstract attributes the anomaly to underreaction to negative-tone and quantitative topics and overreaction to high-attention and ambiguous topics.

| Model element | Kelly-program hook |
|---|---|
| news_t (the β regressor) | The purged "pure news" shock, scored by MSRR: F_t = E_{t−1}ᵀR_t, ridge λ̂ averaged over a z-grid, each z vol-targeted to 10% (Kelly, Malamud, Schwab & Xu). |
| β beyond the stock | The paper's contrast of raw, predictable, and pure news, with the stock's own move as the "predictable" benchmark. |
| κ < 1 per trade | The 60% underreaction share and the persistence under delayed implementation. |
| Measurement line | Kelly's option-implied information strand: Kelly-Pástor-Veronesi (JF 2016) and Büchner-Kelly (JFE 2022). |
| Ridge with P ≫ T days | "Virtue of Complexity": out-of-sample R² and Sharpe can rise with parameterization when parameters outnumber observations. |
| A new market as test bed | The authors' own call: "broader evidence across tasks and domains remains an important direction for future work." |

The framing that serves Kelly is speed. A 24-hour Polymarket window measures how fast information is absorbed, which his monthly, 18-month-horizon design cannot see. Because a Polymarket contract has no dividend and no discount-rate component, risk premia explain slow absorption less easily there. The notes found no Kelly text that names prediction markets as an open question, and no Kelly or AQR paper on event contracts. The closest practitioner link is Asness saying AQR is exploring sports betting. The new-market hook is therefore something the thesis creates; Kelly listed no such gap. Two protocol details are worth copying exactly, because he will check them: average the ridge over a z-grid with vol targeting, and report raw, predictable, and pure news side by side.

One item is unverified. The "raw-news Sharpe ≈ 1.1" and the 2,560-dimensional embedding appear only in the thesis draft and need checking against the w35093 PDF.

## Where each piece comes from

The model is new as a combination, and each part is standard. Tags carry over from the notes: [V-text] means the primary text was read, [V-meta] or [V-abs] means the bibliographic record or abstract was checked, [V] means verified by another route, [S] means a search snippet only, and [M] means memory or a textbook, so check it before citing.

| Model piece | Established model and what it gives the thesis | Source and tag |
|---|---|---|
| Ladder as survival curve | A digital paying $1 if S_T > K costs −∂C/∂K = e^{−rτ}Q(S_T > K). A close-above ladder is therefore the risk-neutral survival curve, and its median is the natural location. Sparse, noisy rungs get smoothed in implied-vol space or by penalized densities. The model instead fits the line Φ⁻¹(p) linear in ln K with slope −1/s_t; curvature beyond that line would be a smile. | Breeden & Litzenberger 1978; Shimko 1993; Jackwerth & Rubinstein 1996 [M] |
| μ_t as ladder median | Kalshi densities built by differencing adjacent strikes, with monotonicity enforced outward from the mode. The Kalshi median beats the Bloomberg consensus on headline CPI (MAE 0.063 vs 0.081), and the densities are well calibrated in PIT tests for CPI and FOMC. | Diercks, Katz & Wright 2026 [V-text]; FEDS/NBER numbers unconfirmed |
| Touch form | Reflection principle: P(touch) = 2Φ(−distance/(σ√τ)) for a driftless log price. The code already applies `ndtri(1 − P/2)` to hit, reach, touch, and dip contracts (`scripts/ingest/13_reaction.py`, lines 87 and 181). That implements the notes' recommended "Φ⁻¹(p/2)" form. | Textbook [M] |
| κ as error-correction speed | The Polymarket row of a two-market VECM in which ln S and the contract-implied ln Ŝ share one efficient price with cointegrating vector (1, −1); κ is that row's adjustment coefficient α, here applied per trade. Gonzalo-Granger's component share uses exactly these speeds, and Hasbrouck's information share adds the innovation covariance. | Hasbrouck 1995; Gonzalo & Granger 1995 [M] |
| Empirical template | Options against stocks: options carry about 17% of price discovery. | Chakravarty, Gulen & Mayhew, JF 2004 [V-meta] |
| Report κ, with no headline information share | IS and CS mix leadership with relative noise whenever the two series differ in noisiness. Yan & Zivot reach the same conclusion in a structural model. | Putniņš 2013 [V-meta]; Yan & Zivot 2010 [V-meta] |
| Partial adjustment | Each trade closes a fixed share of the gap between the price and its fair value, which is the partial-adjustment price model. | Amihud & Mendelson 1987, "Trading mechanisms and stock returns: an empirical investigation," JF [needs checking] |
| Efficient price and noise separated | A state-space model splits the efficient price from transaction noise in observed quotes, which is the role of the Kalman filter here. | Hasbrouck 1993, "Assessing the quality of a security market: a new approach to transaction-cost measurement," RFS, and Hasbrouck's state-space work [needs checking] |
| Fair value at the contract's date | A digital paying $1 if S_T > K has price Φ(d₂), so Φ⁻¹(p) is linear in ln K with scale σ√τ. Under the pricing probabilities, E[ln S_T] = ln S_t − ½σ²τ, which gives x*_t. | Black-Scholes digital pricing; Itô's lemma [M] |
| Why κ < 1 is plausible | Gradual information diffusion, inattention to linked assets, and inattention on low-attention days all predict slow response in a thin, little-watched market. | Hong & Stein 1999; Cohen & Frazzini 2008; DellaVigna & Pollet 2009 [M] |
| Speed benchmarks | Betfair prices after goals "update swiftly and fully." Kalshi trails fed funds futures by seconds at macro releases, with displayed depth about 1/140 of futures. Single-stock ladders at about $0.05M/day sit at the thin extreme, so a slow κ is plausible; Test 1 must separate behavior from staleness. | Croxson & Reade 2014 [V bibliographic]; BMLL 2026 [V], practitioner |
| Trade clock for speed and noise | Brownian motion on a random information clock gives finite-variance fat tails (Clark). The trade count is a better clock than volume and restores near-normality (Ané-Geman); Murphy & Izzeldin dispute how much. Dividing ξ by √trades should remove most of the excess kurtosis of 7. The model applies the same clock to speed through κ_t = 1 − (1 − κ)^{n_t}. | Clark 1973 [M]; Ané & Geman 2000 [V-meta]; Murphy & Izzeldin 2005 [V-meta] |
| Variance hump | The measured variance peaks at 1.39 in the 50–80¢ bucket and falls at the extremes. A Wright-Fisher model would predict the opposite U-shape (about 2.8× at 5¢/95¢ in ξ units). The hump fits the digital model plus edge damping from the 1¢ tick. Because all candidate models are symmetric in p ↔ 1−p, the asymmetric peak is probably a composition effect; recompute the profile by contract type and τ tercile before interpreting it. | Interdisciplinary notes §7; Feder et al.; Dalen [V] |
| Touch drift | A favorite-longshot intercept. On Polymarket, purchases under 10¢ lose 19.3¢ per dollar, and the size of the bias depends on whether contracts are grouped by parent event. The bias grows with time to expiry. Snowberg & Wolfers attribute it to probability misperception (the alternative was risk-love). An overpriced touch contract whose premium decays shows up as a mirror-image intercept for up and down barriers. That matches the observed ±0.27. Which sign means "premium decays" depends on the code's direction convention and still needs checking. | Cardozo & Rivero-Wildemauwe [V-abs]; Page & Clemen 2013 [V bibliographic]; Snowberg & Wolfers 2010 [V] |
| Rationality check | For a martingale belief, expected squared movement equals expected reduction in p(1−p). The Betfair in-play statistic is 1.046, falling to 1.012 after small trades are dropped. In this model, excess movement means ω is too large for the information arriving. | Augenblick & Rabin 2021 [V-text]; volume and pages from memory |

## The four tests

Estimation is one state-space model fitted by maximum likelihood with a Kalman filter, so a senior thesis can defend each line. The observation line uses close-above strikes only. Drop rungs outside 3–97¢, where one 1¢ tick moves the transformed price by about 0.7. Let the quote noise e_{i,t} have a larger variance for rungs near the edges of that range. A ladder with one live rung identifies μ_t only if s_t is fixed at σ_IV√τ from listed options or realized volatility; the thesis should state that fallback. The filter runs over the pooled company-day panel (about 230 company-days). Take p-values from a wild cluster bootstrap, because 34–61 date clusters are too few for asymptotic cluster standard errors [M: Cameron-Gelbach-Miller 2008]. Use a market control for common days, and cluster by day and company.

### Test 1: underreaction or noise (κ)

This is the decisive test. Underreaction means κ per trade below 1, estimated by the Kalman filter with quote noise modeled explicitly. Equivalently, the filtered gap between the stock and the ladder predicts the ladder's next move. Estimate it on company-days with trades at both ends of both windows, next to the unrestricted sample. The stale-price filter stays as a robustness check, because a contract that did not trade yesterday shows mechanical "catch-up" today. Dimson-style summed lag betas correct the same nonsynchronous-trading artifact in stocks [M].

- κ < 1 on the filtered sample: underreaction, and the ladder closes the gap with the stock over the day's trades.
- κ = 1: the 0.58 is measurement noise in an otherwise efficient market.
- κ < 1 only on the unfiltered sample: staleness.

### Test 2: news beyond the stock (β)

With x*_t in the equation, β measures whether the MSRR shock moves the ladder beyond what the stock already did. The primary statistic is the t-statistic of the pooled slope; it draws on about 230 company-days where the money test has 61 daily portfolio returns. The money return of a rule that trades the predicted gap is the economic translation, and it leads. Section "What we already know" gives the power arithmetic. Fat tails make it worse: Opdyke's non-normal variance correction raises the Sharpe standard error when kurtosis is about 7 [V-meta; formula from memory]. The Ledoit-Wolf studentized block bootstrap is the robust CI [V-meta], although O'Connor shows it has little power at small T [V-meta]. Because the thesis tried several targets, panels, and cuts, it should state how many specifications it ran and report a Holm-adjusted p-value or a deflated Sharpe for the headline [M: Harvey-Liu-Zhu 2016; Bailey-López de Prado 2014].

- A significant β: the news shock adds information beyond the stock.
- An insignificant β: report an upper bound, for example "news beyond the stock moves the ladder by at most X standard units, and the money Sharpe CI excludes anything above 0.08/day."

### Test 3: the trade clock (ω)

Regress η̂_t² on n_t. The Clark and Ané-Geman null is a zero intercept and a slope proportional to ω². Then compare the excess kurtosis of η̂_t/√n_t with the current 7, using a company-day bootstrap CI because kurtosis is very noisy at n ≈ 230. Drop zero-trade days or report them separately, because they create a point mass at ξ = 0 that inflates kurtosis by itself. Run the same test on the stock with its own trade count as a control.

- Kurtosis falls sharply after dividing by √trades: the trade clock explains the lumpy moves.
- The stock normalizes and Polymarket does not: the fat tails originate in market microstructure.

### Test 4: one location fits the whole ladder, and the touch wedge

The model's central restriction is that every strike shares one μ_t. Check it on the filter's measurement residuals. `18_ladder.py` already leaves touch contracts out of the ladder fit, so estimate μ_t from close-above rungs only. Then treat touch rungs as an out-of-sample overpricing test: the predicted touch price is 2Φ(−|ln K − μ_t|/s_t), and observed minus predicted is the longshot wedge. Report it conditional on price bucket and grouped by parent event, following Cardozo & Rivero-Wildemauwe. As a consistency check, run the Augenblick-Rabin statistic on the same panel. Its small-sample rule requires total movement Σ(Δp)² ≥ 3 before the normal approximation holds [V-text]. At typical daily moves of about 5¢ over about 230 company-days, total movement is roughly 0.6, well below that threshold. The thesis should report the number and treat the statistic as descriptive unless pooling across rungs lifts it above 3.

- Systematic curvature in ln K: the ladder has a smile and one location does not fit.
- A wedge that lines up with the published 19.3¢ longshot bias: touch contracts price like the rest of Polymarket.

### What decides the grade

Four outcomes make the 9/10 thesis overall. First, κ per trade is below 1 on the both-ends-traded sample under the wild cluster bootstrap, with quote noise modeled. Second, the gap closes by the end of the day; the market reaches the stock and arrives late. Third, one μ_t fits the close-above ladder and the touch wedge matches the published longshot bias. Fourth, the trade clock removes most of the kurtosis of 7. Together they support a falsifiable claim that connects to w35093's underreaction channel and is new: explicit-probability stock contracts underreact to the stock and catch up within a day, and a residual news shock adds nothing detectable within a stated bound. The notes found no paper relating prediction-market ladders to the underlying stock's price discovery (SSRN 5331995, abstract snippet only).

With liquidity near $0.05M/day, many company-days will fail the both-ends-traded filter, and the filtered sample may leave κ imprecise. A 9/10 result is therefore unguaranteed. The model does guarantee a precise statement whichever way κ falls. If κ equals 1, or falls below 1 only unfiltered, the honest headline is "thin markets track the stock only partially, and we cannot say why."

Next step: fit the filter on the both-ends-traded subsample and report the money Sharpe with its minimum detectable effect next to Kelly's 0.2/day. Reading Sections 2–4 of the w35093 PDF before the defense removes the one unverified risk to the framing.

## What we already know

- **Money.** The money Sharpe is −0.14/day with 95% CI [−0.41, 0.08] over 61 days. Under iid returns the Sharpe standard error is about √((1 + SR²/2)/T) ≈ 0.13/day at T = 61 (Lo 2002 [M]). The minimum detectable daily Sharpe at 80% power is about 0.37 (roughly 5.8 annualized), and detecting 0.2/day takes about 196 days. Kelly's stock-market 3.1 annualized is about 0.2/day, so a Kelly-sized effect would most likely go undetected here. β is therefore a bounded nuisance, and κ leads.
- **Pass-through.** The same-day pass-through of about 0.58 [0.36, 0.77] comes from the same-day regression of the Polymarket standardized move ξ on the stock's standardized move. Under the digital map ξ ≈ Δln S/(σ√Δt); that regression is the state line in ξ units (finance notes Q1; Chakravarty-Gulen-Mayhew mapping logic).
- **News beyond the stock.** Nothing is detected for β so far.
- **ξ facts.** Excess kurtosis is about 7 with overall variance 1.02: the average variance fits a digital-option world while the moves arrive in lumps. Variance peaks at 1.39 in the 50–80¢ bucket. Touch drifts are +0.28 (up) and −0.26 (down). The touch transform is already correct, so the model reads them as a contract-type intercept in the quote noise e_{i,t}. The ξ-based Sharpe is −0.09 over 34 days and belongs in an appendix at most.
- **Panel.** About 230 company-days across 34–61 date clusters.

## Considered and dropped

- **Wright-Fisher diffusion and Kimura fixation.** It predicts a U-shaped variance by price where the data show a hump, it has no deadline, and its "allele" has no observable underlying asset.
- **Frequency Increment Test.** A model-free martingale mean test that the dynamics regression and Augenblick-Rabin already cover.
- **Hawkes/ETAS self-excitation.** Event counts per contract are too small to estimate a branching ratio, the trade clock already absorbs clustering into Var(η), and fitting reliability is a known concern.
- **Honeybee cross-inhibition and SIR spread.** Seeley et al.'s deadlock model implies predictable drift away from 50¢, which breaks calibration; SIR is useful only as a kernel shape.
- **Constant-volatility logit diffusion (Shiryaev, Dalen).** A legitimate alternative variance shape, but the underlying is a diffusing stock price, so the digital map is the right null. Keep logit as a one-line robustness check.
- **Jacobi diffusion and Taleb's election martingale.** Jacobi mean reversion is not a martingale, and Clayton shows Taleb's volatility claim fails in general.
- **Full IS/CS/ILS price-discovery shares.** With stale Polymarket prices, IS_stock ≈ 1 holds by construction, and κ already is the Gonzalo-Granger speed. ILS can go in an appendix.
- **Topic-level 60/40 split of β.** The right Kelly mirror, but splitting an undetectable β makes it less precise.
- **Option-implied ladders as x*.** A cleaner fair value, Q(S_T > K) from listed options, but it needs new data. Use it only to supply s_t = σ_IV√τ.

## References

| Reference | Status |
|---|---|
| Didisheim, Kelly, Pourmohammadi & Tian, "The Inefficient Pricing of News," NBER w35093 (2026): [NBER](https://www.nber.org/papers/w35093); [VoxEU column](https://cepr.org/index%2Ephp/voxeu/columns/inefficient-pricing-news) | Verified (abstract and column); PDF body unread; SSRN 6540399 unverified |
| Kelly, Malamud, Schwab & Xu, "Scaling Point-in-Time Language Models," arXiv 2607.11889 / NBER w35247 (2026): [arXiv](https://arxiv.org/html/2607.11889v2) | Verified |
| Kelly, Malamud & Zhou, "The Virtue of Complexity in Return Prediction," JF 79(1) 2024: [EconPapers](https://econpapers.repec.org/RePEc:bla:jfinan:v:79:y:2024:i:1:p:459-503) | Verified (meta) |
| Kelly, Pástor & Veronesi (JF 2016); Büchner & Kelly (JFE 2022); Jensen, Kelly & Pedersen (JF 2023); Chen, Kelly & Xiu (SSRN 4416687): [Kelly site](https://www.bryankellyacademic.org/); [SSRN](https://ssrn.com/abstract=4416687) | Venue from Kelly's CV only; check journal pages |
| Diercks, Katz & Wright, "Kalshi and the Rise of Macro Markets" (2026): [ECB PDF](https://www.ecb.europa.eu/press/conferences/shared/pdf/20261005_monpolconf/Wright_paper.pdf) | Verified (text); FEDS/NBER numbers unconfirmed |
| Augenblick & Rabin, QJE 136(2) 2021: [PDF](https://faculty.haas.berkeley.edu/ned/AugenblickRabin_MovementUncertainty.pdf) | Verified (text); volume and pages from memory |
| Augenblick & Lazarus, "Excess Movement in Option-Implied Beliefs": [OptionMetrics](https://optionmetrics.com/research/n-augenblick-e-lazarus-excess-movement-in-option-implied-beliefs/) | Meta only; JF 2026 unverified |
| Ané & Geman, JF 55(5) 2000: [IDEAS](https://ideas.repec.org/a/bla/jfinan/v55y2000i5p2259-2284.html); Murphy & Izzeldin (2005): [IDEAS](https://ideas.repec.org/p/wpa/wuwpfi/0512005.html) | Verified (meta) |
| Putniņš, JEF 23 (2013): [EconPapers](https://econpapers.repec.org/RePEc:eee:empfin:v:23:y:2013:i:c:p:68-83); Yan & Zivot, JFM 13(1) 2010: [IDEAS](https://ideas.repec.org/a/eee/finmar/v13y2010i1p1-19.html) | Verified (meta); ILS exponent form unchecked |
| Chakravarty, Gulen & Mayhew, JF 59(3) 2004: [record](https://katalog.lib.cas.cz/KNAV/EdsRecord/edsjsr,edsjsr.3694735) | Verified (meta) |
| Ng, Peng, Tao & Zhou, SSRN 5331995: [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5331995) | Abstract snippet only |
| Opdyke, JAM 8(5) 2007: [Springer](https://link.springer.com/content/pdf/10.1057%2Fpalgrave.jam.2250084.pdf); Ledoit & Wolf, JEF 15(5) 2008: [IDEAS](https://ideas.repec.org/a/eee/empfin/v15y2008i5p850-859.html); O'Connor (2024): [EJW](https://econjwatch.org/file_download/1300/OConnorMar2024.pdf) | Verified (meta); Opdyke formula from memory |
| Croxson & Reade, EJ 124 (2014): [EconPapers](https://econpapers.repec.org/RePEc:wly:econjl:v:124:y:2014:i:575:p:62-91); Page & Clemen, EJ 123 (2013): [IDEAS](https://ideas.repec.org/a/ecj/econjl/v123y2013i568p491-513.html); Snowberg & Wolfers, JPE 2010: [NBER](https://www.nber.org/papers/w15923) | Verified (bibliographic) |
| Cardozo & Rivero-Wildemauwe, arXiv 2609.12878: [arXiv](https://arxiv.org/abs/2609.12878) | Verified (abstract) |
| Prediction-market notes, arXiv 2609.06005 (source for the 3–97¢ rung rule): [arXiv](https://arxiv.org/abs/2609.06005) | Context source; status not recorded |
| BMLL, "When Kalshi and Fed funds futures disagree" (2026): [BMLL](https://www.bmlltech.com/news/market-insight/when-kalshi-and-fed-funds-futures-disagree) | Verified; practitioner, unreviewed |
| Dalen, arXiv 2510.15205: [arXiv](https://arxiv.org/html/2510.15205v2) | Verified; real-data results thin |
| Feder, Kryazhimskiy & Plotkin, Genetics 2014: [ar5iv](https://ar5iv.arxiv.org/html/1302.0452); Clayton, arXiv 1907.01576: [ar5iv](https://ar5iv.labs.arxiv.org/html/1907.01576); Bacry, Mastromatteo & Muzy (2015): [arXiv](https://arxiv.org/abs/1502.04592); Hawkes fitting reliability, arXiv 1406.3967: [ar5iv](https://ar5iv.labs.arxiv.org/abs/1406.3967v1); Seeley et al., Science 2012: [PDF](https://www.shoalsmarinelaboratory.org/sites/default/files/media/2026-02/Seeley%20et%20al.%202011_SML164.pdf); Wright-Fisher fixation: [Wikipedia](https://Www.Wikipedia.org/wiki/Fixation_(population_genetics)) | Verified (dropped-models section); Seeley DOI conflict unresolved |
| Asness/AQR sports betting: [Bloomberg Law](https://news.bloomberglaw.com/private-equity/cliff-asness-says-aqr-is-exploring-a-push-into-sports-betting) | Press only |
| Hasbrouck (1995); Hasbrouck (1993) [needs checking]; Amihud & Mendelson (1987) [needs checking]; Gonzalo & Granger (1995); Breeden & Litzenberger (1978); Shimko (1993); Jackwerth & Rubinstein (1996); Clark (1973); Hong & Stein (1999); Cohen & Frazzini (2008); DellaVigna & Pollet (2009); Lo (2002); Harvey, Liu & Zhu (2016); Bailey & López de Prado (2014); Cameron, Gelbach & Miller (2008); Dimson (1979) | From memory [M]; check journal pages before citing |
