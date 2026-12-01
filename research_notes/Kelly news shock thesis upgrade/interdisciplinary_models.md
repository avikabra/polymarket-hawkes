# Interdisciplinary stochastic models for binary prediction-market prices (population genetics, biology, neuroscience)

Scope: Polymarket contracts on 61 public companies; price p in (0,1) resolves to 0 or 1; the thesis currently standardizes moves as xi = Delta[Phi^-1(p) * sqrt(tau)] / sqrt(Delta t). Empirical facts supplied by the coordinator (not re-verified here): Var(xi) ~ 1.02, excess kurtosis ~ 7, xi-variance by price bucket peaks in 50-80c (~1.39), touch contracts drift, ~$0.05M/day volume.

Verification legend: "verified" = equation or claim read on a primary page (arXiv/ar5iv full text or publisher/RePEc record) during this session. "UNVERIFIED (textbook)" = standard result I am stating from domain knowledge; no primary page was fetched in this session. Everything under "Inferences" is my own derivation, not a literature claim.

---

## 1. Wright-Fisher diffusion, Kimura fixation probability, and the exact correspondence to a calibrated binary price

### Takeaway
The neutral Wright-Fisher (WF) diffusion is a bounded martingale on [0,1] absorbed at 0 or 1 with P(fix at 1) = X_0, which is exactly the defining property of a calibrated binary price. Its signature is Var(dp | p) proportional to p(1-p), which makes arcsin(sqrt p) the variance-stabilizing coordinate (not the probit, not the logit). It has no deadline: absorption time is random, so a prediction market with a fixed resolution date needs a time-changed WF.

### Cited Findings
- Kimura (1962), "On the probability of fixation of mutant genes in a population," Genetics 47(6):713-719, doi 10.1093/genetics/47.6.713; gives fixation probability in terms of initial frequency, selection coefficients and effective population number, extending Fisher and Kimura (1957) to arbitrary dominance — [bibsonomy record / Kimura PDF copy](https://www.zoology.ubc.ca/~mmosmond/let/pdfs/Kimura_1962.pdf) (PDF returned HTTP 403 to my fetcher; bibliographic data confirmed via search snippet and [Wikipedia: Fixation](https://Www.Wikipedia.org/wiki/Fixation_(population_genetics)))
- Neutral case: fixation probability equals the initial frequency of the allele — [Wikipedia: Fixation (population genetics)](https://Www.Wikipedia.org/wiki/Fixation_(population_genetics)) (secondary; consistent with Kimura 1962)
- Genic-selection formula as commonly restated: u(p) = (1 - e^{-4 N_e s p}) / (1 - e^{-4 N_e s}) (diploid convention); other papers write (1 - e^{-N f_0 s})/(1 - e^{-N s}) — the factor 4 vs 1 or 2 reflects ploidy and the definition of s and N — [arXiv physics/0305001](https://arxiv.org/pdf/physics/0305001); [arXiv 1601.06943](https://arxiv.org/pdf/1601.06943). Equation in the Kimura original not read directly (403); treat the constant as convention-dependent.
- Kimura & Ohta, "The average number of generations until fixation of a mutant gene in a finite population" (Genetics 1969) — [PubMed 17248440](https://pubmed.ncbi.nlm.nih.gov/17248440/) (title only verified)
- UNVERIFIED (textbook: Ewens, *Mathematical Population Genetics* I, 2nd ed. 2004, ch. 4-5; Ethier & Kurtz, *Markov Processes* 1986, ch. 10):
  - WF diffusion: dX = s X(1-X) dt + sqrt(X(1-X)/N_e) dW (haploid scaling; diploid uses 2N_e). Generator (1/2N_e) x(1-x) d^2/dx^2 + s x(1-x) d/dx. With mutation the drift becomes linear (theta_1 (1-x) - theta_2 x) and the process is a Jacobi diffusion with Beta stationary law.
  - Neutral mean absorption time from p: t_bar(p) = -2N_e [p ln p + (1-p) ln(1-p)] (haploid) or -4N_e[...] (diploid) generations; maximal at p = 1/2 (= 2N_e ln 2 * 2 for diploid).
  - Fisher's angular transform theta = arcsin(sqrt p) stabilizes binomial sampling variance: Var(Delta theta) ~ 1/(4n) independent of p.
  - Ethier & Kurtz prove WF Markov chains converge to this diffusion.

### Inferences
- Correspondence table (my mapping, not from a source):
  - allele frequency X_t <-> YES price p_t; fixation <-> resolves YES; loss <-> resolves NO.
  - neutrality (s = 0) <-> calibrated/martingale price; P(fix) = X_0 <-> P(YES) = p_t.
  - selection coefficient s <-> systematic drift in the price (a non-martingale component: bias, risk premium, slow incorporation of information). Under WF the drift is s p(1-p): largest at 50c, vanishing at the boundaries.
  - 1/N_e <-> diffusion intensity per unit time ("information arrival rate" / effective number of independent trader opinions sampled). Low liquidity = small N_e = large per-period variance.
  - generation time <-> calendar time only after a time change; WF has no terminal date.
- Itô algebra for neutral WF (sigma^2 := 1/N_e per unit time): with theta = arcsin sqrt(p), theta' = 1/(2 sqrt(p(1-p))), so d theta = (sigma/2) dW + sigma^2 (2p-1)/(8 sqrt(p(1-p))) dt. Diffusion coefficient is constant sigma^2/4; there is a deterministic Itô drift pushing theta away from pi/4 (toward the boundary already closer). So Var(Delta arcsin sqrt p) is flat in p under WF, while Var(Delta Phi^-1(p)) = sigma^2 p(1-p)/phi(Phi^-1(p))^2 and Var(Delta logit p) = sigma^2/(p(1-p)) both rise toward the edges (U-shape).
- Fixed resolution date: a neutral WF with constant N_e has positive probability of being interior at any fixed T, so it cannot be a literal model of a dated contract. A time-changed WF, dp = sqrt(lambda(t) p(1-p)) dW with integral_0^T lambda(t) dt = infinity, is absorbed by T. lambda(t) is then the analogue of the digital option's 1/tau clock. This is the natural "WF with a deadline" generalization; I found no literature applying it to prediction markets.
- Model-free identity any calibrated binary must satisfy (follows from martingale + resolution): E_t[ sum_{u>=t} (Delta p_u)^2 ] = p_t(1-p_t). WF, logit-diffusion and the digital-option model all satisfy it; it is a test of calibration, not of shape (see Q4, Augenblick-Rabin).
- Pólya urn analogue (UNVERIFIED, textbook): Bayesian learning of a Bernoulli rate with Beta prior gives a posterior-mean martingale with conditional variance p(1-p)/(n+a+b+1)^2, i.e., WF-shaped variance with a deterministic, decreasing clock. This is the information-economic story that produces the WF shape.

### Gaps
- Could not open Kimura (1962) PDF (403), so the exact constant (4N_e s vs 2N_e s) is from secondary restatements.
- Did not fetch Ewens or Ethier & Kurtz pages; textbook formulas above are flagged UNVERIFIED.
- No source found that applies WF or Kimura fixation directly to prediction-market prices.

---

## 2. Estimating s and N_e from short, noisy allele-frequency time series (FIT and alternatives)

### Takeaway
The Frequency Increment Test (Feder, Kryazhimskiy & Plotkin 2014) maps one-to-one onto a prediction-market price: rescale each increment by sqrt(p(1-p) Delta t), then a one-sample t-test of zero mean tests neutrality (martingale) and the sample variance of the rescaled increments estimates 1/N_e. It needs only >= 3 time points, is far better calibrated than the chi-square likelihood-ratio test of Bollback et al. (2008), but assumes frequencies stay away from 0 and 1 and negligible sampling noise. Likelihood/HMM/ABC methods (Bollback 2008, Malaspinas 2012, Mathieson & McVean 2013, WFABC 2015) handle sampling noise but need many loci or many time points to pin down N_e.

### Cited Findings
- Feder, Kryazhimskiy & Plotkin (2014), "Identifying signatures of selection in genetic time series," Genetics 196:509-522; arXiv 1302.0452 — [ar5iv full text](https://ar5iv.arxiv.org/html/1302.0452); [PMC4295721](https://pmc.ncbi.nlm.nih.gov/articles/PMC4295721) (verified):
  - Rescaled increments: Y_i = (nu_i - nu_{i-1}) / sqrt(2 nu_{i-1}(1 - nu_{i-1})(t_i - t_{i-1})), i = 1..L.
  - Under neutrality Y_i are approximately independent N(0, 1/N); N plays the role of the unknown variance.
  - Statistic t_FI = Ybar / sqrt(S^2/L), Student t with L-1 df under neutrality; described as most powerful similar test when frequencies stay away from 0 and 1.
  - Needs at least 3 sampled time points (L >= 2).
  - Approximation derived from a Gaussian approximation to the Moran process (Pollett; Kurtz limit theorems); paper notes WF is not density-dependent so it is not strictly valid there but works well in practice.
  - Neutral increment variance sigma_n^2 = 2 xi(1-xi) Delta t (the factor 2 is Moran scaling). With selection: E[X(t)] ~ g(t,x_0) + M(Delta t, g)(X(t') - g), Var ~ sigma^2(Delta t, g)/N, with g(t,x_0) = x_0/(x_0 + (1-x_0)e^{-st}), M(Delta t, xi) = e^{-s Delta t}(xi + (1-xi)e^{-s Delta t})^{-2}.
  - Sampling noise assumed negligible; at n = 500 P-values accurate; at n <= 100 both FIT and LRT become conservative and lose power. Simulations kept T <= N/10 to avoid absorption.
  - The chi-square LRT (Bollback et al. 2008) misstates false positives, up to 50x too many rejections at stringent cutoffs; chi-square converges at O(1/sqrt L); LRT N-estimate biased upward with few data. FIT type-I error "an order of magnitude smaller"; FIT slightly more powerful than the empirical LRT; both detect Ns > 10 and lose power when the allele fixes within the window.
- Malaspinas et al. (2012, Genetics): likelihood method jointly estimating selection coefficient and allele age from time-serial data at a single diallelic locus; extends Bollback et al. (2008) — [PMC3454883 / Berkeley tech report 815](https://statistics.berkeley.edu/tech-reports/815) (abstract-level verified)
- Foll, Shim & Jensen, WFABC: approximate Bayesian computation under WF to infer N_e and s from time-sampled data; pools many sites to estimate N_e, then uses it as a prior for per-site s — [arXiv 1409.8529](https://arxiv.org/pdf/1409.8529) (preprint verified; journal details Mol. Ecol. Resour. 2015 not confirmed on a primary page)
- Mathieson & McVean (2013, Genetics) and Terhorst, Kamm & Song (2015, PNAS, multi-locus): not found on a primary page in this session — UNVERIFIED. (WFABC compares against Mathieson & McVean in simulations, per search snippet.)

### Inferences
- Direct prediction-market translation of FIT: for contract k with daily prices p_0..p_L, Y_i = Delta p_i / sqrt(p_{i-1}(1-p_{i-1}) Delta t) (drop the Moran factor 2; it only rescales N_e). Then:
  - Mean test (H0: E[Y] = 0) is a martingale/calibration test. Important: because the scaling sqrt(p_{i-1}(1-p_{i-1})) is known at i-1, E[Y_i] = 0 under ANY martingale, not only WF. So the FIT mean test is model-free for calibration; only the variance interpretation is WF-specific.
  - By contrast the thesis's xi = Delta[Phi^-1(p) sqrt(tau)] applies a nonlinear transform to the level; its mean is zero only if Phi^-1(p) sqrt(tau) is itself a martingale (true under the Bachelier/Black-Scholes digital, not in general). An observed drift in xi can therefore be a transform artifact; FIT's Y avoids this.
  - Variance: Var(Y) estimates 1/N_e per unit time, i.e., a contract-level "effective number of independent opinions". With L = 30 increments the relative SE of a variance estimate is about sqrt(2/(L-1)) ~ 26% under Gaussianity, and much worse at excess kurtosis 7 (SE of sample variance scales with sqrt((kappa_excess + 2)/L)); pooling across contracts (WFABC-style hierarchical N_e) is the realistic route.
  - "Selection" s per contract can be estimated from the FIT mean or by the Feder g(t,x_0) logistic trajectory; Ns > 10 is the power threshold, so with thin liquidity (large per-step noise, small N_e) only strong drift is detectable.
- Boundary problem transfers: FIT assumes frequencies away from 0/1; contracts priced <5c or >95c should be excluded or handled with the arcsine version (Y' = Delta arcsin sqrt p / sqrt(Delta t), whose variance is sigma^2/4 under WF).
- Microstructure noise (bid-ask bounce, 1c tick) plays the role of finite sample size n in genetics; Feder et al.'s finding that n <= 100 makes tests conservative suggests filtering (as in Dalen 2025, Q4) before FIT.

### Gaps
- Did not verify Bollback, York & Nielsen (2008) on a primary page (only via Feder et al.'s discussion).
- Mathieson & McVean (2013) and Terhorst et al. (2015) not verified.
- No literature found that applies FIT to financial or prediction-market prices.

---

## 3. Jacobi diffusion in finance and Taleb's election-martingale argument (plus responses)

### Takeaway
Jacobi (Wright-Fisher-type) diffusions are established in finance for bounded quantities (bounded short rates, squared volatility, smooth transitions), but I found no published use for prediction-market probabilities. Taleb (2018) models election forecasts as a sigmoid (erf) of an arithmetic Brownian motion and claims high uncertainty pins prices near 50% and reduces their volatility; Clayton (2019) shows the second claim is false in general and that any forecaster's probabilities are automatically martingales under its own filtration.

### Cited Findings
- Delbaen & Shirakawa (2002), "An interest rate model with upper and lower bounds," Asia-Pacific Financial Markets 9(3-4):191-209: short rate confined between bounds; rate converges in law to a Beta distribution; arbitrage-free bond price bounds tight for narrow ranges — [typeset summary](https://typeset.io/pdf/an-interest-rate-model-with-upper-and-lower-bounds-46erv1ot2q.pdf); [MaRDI record](https://portal.mardi4nfdi.de/wiki/Publication:1421690) (bibliographic/abstract-level)
- Gourieroux & Jasiak (2006), "Multivariate Jacobi process with application to smooth transitions," Journal of Econometrics 131(1-2):475-505 — [IDEAS](https://ideas.repec.org/a/eee/econom/v131y2006i1-2p475-505.html) (citation verified; content not read). No source found linking it to recovery rates.
- Ackerer, Filipović & Pulido (2018), "The Jacobi stochastic volatility model," Finance and Stochastics 22(3):667-700, doi 10.1007/s00780-018-0364-8: squared volatility follows a Jacobi process; nests Heston as a limit; closed-form Gram-Charlier A expansion of log-return density; series formulas for European, forward-start and Asian options — [arXiv 1605.07099](https://arxiv.org/abs/1605.07099v1); [EPFL Infoscience](https://infoscience.epfl.ch/record/257261?ln=fr)
- Kaplun dissertation on bounded short-rate models with Ehrenfest and Jacobi processes — [TU Dortmund](https://eldorado.tu-dortmund.de:443/bitstream/2003/27457/1/Kaplun_Dissertation.pdf) (title-level)
- Taleb (2018), "Election predictions as martingales: an arbitrage approach," Quantitative Finance 18(1):1-5; arXiv 1703.06351 — [ar5iv](https://ar5iv.labs.arxiv.org/html/1703.06351); [RePEc](https://econpapers.repec.org/RePEc:taf:quantf:v:18:y:2018:i:1:p:1-5) (verified):
  - Shadow process (eq. 5): dX_t = sigma^2 X_t dt + sigma dW_t; forecast Y = S(X), S(x) = 1/2 + (1/2) erf(x).
  - Binary price (eq. 1): B(Y_0, sigma, t_0, T) = (1/2) erfc( (l - erf^{-1}(2Y_0 - 1) e^{sigma^2 (T-t_0)}) / sqrt(e^{2 sigma^2 (T-t_0)} - 1) ), threshold l default 0.5.
  - Volatility link (eq. 4): s ~ sqrt( e^{-2 erf^{-1}(2Y_0-1)^2} (e^{2 sigma^2 (T-t_0)} - 1) / (2 pi) ); eq. 2 inverts it (approximate).
  - Claims: under high uncertainty the arbitrage value moves toward 50%; "the higher the uncertainty of the underlying security, the lower the volatility of the binary option"; B capped/floored at Y. Links martingale pricing to Brier score (de Finetti's L2 loss minimized at the conditional expectation) conceptually, not by proof. No empirical validation in the paper.
- Clayton (2019), "Election predictions are arbitrage-free: response to Taleb," arXiv 1907.01576 — [ar5iv](https://ar5iv.labs.arxiv.org/html/1907.01576) (verified):
  - Any forecast B(t,T) = P[Y_T > l | F_t] is a martingale by the tower property; no arbitrage unless the two probability measures are not equivalent.
  - The "standard result" that higher volatility makes the binary less variable is false: with a Brownian model with drift and threshold at the projected mean, the midpoint price is Uniform[0,1] for any sigma; "the variability of the paths of the option price may be completely independent of the volatility in the underlying."
  - Brownian binary: B(t,T) = 1 - Phi((l - Y_t - mu(T-t)) / (sigma sqrt(T-t))).
  - Does not mention Madeka.
- Madeka, "Accurate prediction of electoral outcomes," arXiv 1704.02664, models the electoral trajectory with a diffusion process; Taleb's paper thanks Madeka as working on a similar problem — [arXiv 1704.02664](https://web3.arxiv.org/pdf/1704.02664v2) (search-snippet level; full text not read). A Taleb-Madeka paper "All roads lead to quantitative finance" is referenced in a secondary source only — UNVERIFIED.
- Gelman's blog discussion of the martingale property of probabilistic election forecasts — [Statistical Modeling blog, 2020-10-12](https://statmodeling.stat.columbia.edu/2020/10/12/more-on-martingale-property-of-probabilistic-forecasts-and-some-other-issues-with-our-election-model/) (secondary, opinion)

### Inferences
- Taleb's B is a probit-of-Gaussian construction: erf^{-1}(2Y-1) = Phi^{-1}(Y)/sqrt(2). Structurally it is the same family as the thesis's digital-option standardization (Phi^{-1} of price is a Gaussian state variable); the Jacobi/WF family is a genuinely different variance shape (p(1-p) rather than phi(Phi^{-1}(p))^2).
- Clayton's uniform-at-midpoint result is the relevant check for the thesis: under the digital model the unconditional distribution of prices depends on where the strike sits, so price-bucket composition differs across contracts and buckets mix different tau. This matters when comparing variance across buckets (Q7).
- A Jacobi diffusion with linear drift kappa(theta - p) is mean-reverting, hence NOT a martingale unless kappa = 0; for a calibrated price only the driftless (neutral WF) member, or a time-changed one, is admissible. Jacobi models in finance (rates, vol) are used for physical-measure dynamics where mean reversion is allowed; their transfer to prediction markets is limited to the diffusion coefficient shape.

### Gaps
- Gourieroux & Jasiak content and Delbaen & Shirakawa equations not read in full.
- No paper found using a Jacobi diffusion for default probabilities, recovery rates, or prediction-market prices (searched; not exhaustive).
- Could not confirm a published Madeka response to Taleb.

---

## 4. Logit/probit diffusions and the martingale property of probability forecasts

### Takeaway
There is a direct literature. Augenblick & Rabin (2021, QJE) give a model-free test: for any rational (martingale) belief, expected squared movement equals expected reduction in p(1-p). Dalen (2025, arXiv) proposes a risk-neutral logit jump-diffusion for prediction-market prices with an explicit martingale drift and calibration on Polymarket data. A Bayesian observer of a Gaussian signal about a binary state has dp = mu p(1-p) dW (Shiryaev/Wonham filter), i.e., constant-volatility logit: price variance proportional to p^2(1-p)^2, which is steeper at the edges than either WF or the digital option.

### Cited Findings
- Augenblick & Rabin (2021), "Belief movement, uncertainty reduction, and rational updating," QJE 136(2):933-985 — [RePEc](https://econpapers.repec.org/RePEc:oup:qjecon:v:136:y:2021:i:2:p:933-985.); [working paper PDF](https://faculty.haas.berkeley.edu/ned/AugenblickRabin_MovementUncertainty.pdf) (PDF could not be parsed by my fetcher; definitions confirmed via search snippet quoting the paper and via [Augenblick-Lazarus arXiv 2109.09871](https://arxiv.org/pdf/2109.09871v4)):
  - m_{t,t+1} = (pi_{t+1} - pi_t)^2; r_{t,t+1} = pi_t(1-pi_t) - pi_{t+1}(1-pi_{t+1}); X = m - r; under rational expectations E[X] = 0 for any data-generating process (martingale property).
  - Uncertainty is defined as pi(1-pi); test is a simple means test on pooled belief changes; applied to individual, algorithmic and market beliefs.
- Augenblick & Lazarus apply the excess-movement test to risk-neutral beliefs from S&P index options — [arXiv 2109.09871](https://arxiv.org/pdf/2109.09871v4) (search-snippet level)
- Augenblick, Lazarus & Thaler, "Overinference from weak signals and underinference from strong signals": weak signals produce excess movement (overreaction), strong signals the reverse — [search snippet; paper on Augenblick's page](https://faculty.haas.berkeley.edu/ned) (not read; Betfair application UNVERIFIED)
- Dalen (2025, rev. Apr 2026), "Toward Black-Scholes for prediction markets: a unified kernel and market-maker's handbook," arXiv 2510.15205 — [arXiv HTML v2](https://arxiv.org/html/2510.15205v2) (verified):
  - x_t = logit p_t; dx_t = mu(t,x) dt + sigma_b(t,x) dW_t + integral z N~(dt,dz).
  - Martingale drift: mu = -[ (1/2) S''(x) sigma_b^2 + integral (S(x+z) - S(x) - S'(x) chi(z)) nu_t(dz) ] / S'(x), with S'(x) = p(1-p), S''(x) = p(1-p)(1-2p).
  - Short-horizon Var(Delta p) ~ (p(1-p))^2 * integrated sigma_b^2 + jump term; "realized p-variance is tiny" near 0 or 1 even when logit vol is large.
  - Calibration: trade-weighted mid, clip p to [eps, 1-eps], uniform resampling; heteroskedastic noise variance regressed on spread, depth, trade rate, imbalance; Kalman/UKF/particle filter for x_t; EM mixture separating Gaussian diffusion from jumps (posterior jump probabilities); re-impose martingale drift; spline-smooth a belief-vol surface over time-to-resolution and moneyness.
  - Experiments use "20 high-volume event trades from Polymarket" with added synthetic noise; headline results are on synthetic paths; real-data results not clearly reported.
- UNVERIFIED (textbook: Liptser & Shiryaev, *Statistics of Random Processes*; Peskir & Shiryaev 2006, *Optimal Stopping and Free-Boundary Problems*): observing dY = theta dt + dW with theta in {0, mu}, the posterior pi_t = P(theta = mu | F_t^Y) satisfies dpi = mu pi(1-pi) dW_hat (innovation Brownian motion). Equivalently logit(pi) is a Brownian motion with drift; this is the sequential probability ratio test / drift-diffusion structure (Q6).

### Inferences
- Three information structures produce three variance shapes, all compatible with the martingale property:
  1. Learning from discrete Bernoulli draws / sampling opinions (Pólya urn, WF): Var(dp) proportional to p(1-p).
  2. Learning a binary state from a Gaussian signal (Shiryaev filter, Dalen constant sigma_b, DDM): Var(dp) proportional to p^2(1-p)^2.
  3. Binary event = threshold crossing of a Gaussian state that itself diffuses until a deadline (Bachelier/Black-Scholes digital; Taleb; Clayton): Var(dp) = phi(Phi^{-1}(p))^2 Delta t / tau.
  For "will stock X close above K" contracts, structure 3 is the economically correct one (the underlying literally is a diffusing price), which supports the thesis's current xi as the null, with 1 and 2 as alternatives.
- Augenblick-Rabin excess movement is the right model-free calibration test for this panel: pool X = (Delta p)^2 - [p_t(1-p_t) - p_{t+1}(1-p_{t+1})] over contract-days; E[X] = 0 under any martingale. Positive mean = excess volatility (overreaction to news); negative = underreaction. It does not need tau, strike or a stock-vol input, and it does not care about variance shape.
- Note Dalen's Var(dp) ~ p^2(1-p)^2 sigma_b^2 is exact in the diffusion limit by Itô (S'(x)^2 sigma_b^2), consistent with structure 2.

### Gaps
- Augenblick-Rabin PDF not parsed; numeric findings on market data not extracted.
- No primary source checked for the Shiryaev filter equation in this session.

---

## 5. Hawkes / self-exciting processes (seismology to finance) for news-triggered order flow

### Takeaway
Hawkes (1971) introduced self- and mutually-exciting point processes; Ogata (1988) built the ETAS earthquake-aftershock model on them; Bacry, Mastromatteo & Muzy (2015) review their now-standard use for trade and order-book clustering. For a thinly traded prediction market, a marked Hawkes process (news shock = mainshock, follow-on trades = aftershocks) is a natural, established model for the arrival of moves, and is the leading candidate explanation for excess kurtosis ~ 7 together with a diffusion for the size of moves. I found no published application specifically to prediction-market order flow.

### Cited Findings
- Hawkes (1971), "Spectra of some self-exciting and mutually exciting point processes," Biometrika 58(1):83-90, doi 10.1093/biomet/58.1.83 — [Wikipedia: Hawkes process](https://Www.Wikipedia.org/wiki/Hawkes_process); credited as introducing the temporal self-exciting model — [Reinhart review, arXiv 1708.02647](https://ar5iv.labs.arxiv.org/html/1708.02647)
- Ogata (1988, JASA) is the origin of the ETAS model; productivity of an earthquake is exponential in the triggering magnitude; ETAS is a Hawkes process extended to marked point processes — [ISM review (Japanese)](https://www.ism.ac.jp/editsec/toukei/pdf/69-2-145.pdf); [Reinhart review](https://ar5iv.labs.arxiv.org/html/1708.02647) (exact JASA title/pages not confirmed)
- Bacry, Mastromatteo & Muzy (2015), "Hawkes processes in finance," Market Microstructure and Liquidity 1(1):1550005; arXiv 1502.04592; survey of theory and applications (contagion, optimal execution, full order-book dynamics) — [arXiv](https://arxiv.org/abs/1502.04592); [World Scientific](https://worldscientific.com/doi/abs/10.1142/S2382626615500057)
- "The limits of statistical significance of Hawkes processes fitted to financial data" (arXiv 1406.3967) — [ar5iv](https://ar5iv.labs.arxiv.org/abs/1406.3967v1) (title only; warns about fitting reliability; authors/journal not confirmed here)
- UNVERIFIED (standard): intensity lambda(t) = mu + sum_{t_i < t} phi(t - t_i) (ETAS: kappa(m_i) phi(t - t_i), Omori kernel phi(t) ~ (t + c)^{-p}); stationarity requires branching ratio n = integral phi < 1; fraction of events that are "endogenous" = n.

### Inferences
- Mapping: mu = exogenous news arrival (GDELT/newswire); phi = endogenous follow-on trading; mark = |Delta logit p| or article salience. ETAS-style productivity kappa(m) ~ e^{alpha m} becomes "larger news shocks trigger exponentially more follow-on trades".
- Testable on this data: (a) branching ratio n estimated from trade timestamps per contract (pooled across 61 companies because single contracts are short); (b) kurtosis-vs-horizon: iid jumps give excess kurtosis decaying like 1/h when aggregating h periods; Hawkes clustering makes it decay more slowly; a pure Gaussian diffusion with constant variance has 0 at all horizons; (c) news-conditioned residual analysis: Ogata-style time-rescaling (compensator) residuals should be unit-rate Poisson if the model is right.
- With ~$0.05M/day total volume, event counts per contract are small; a pooled/hierarchical Hawkes with shared kernel is the only realistic estimator.

### Gaps
- Did not read Ogata (1988) or Hawkes (1971) primary pages; formulas flagged UNVERIFIED.
- No primary source found applying Hawkes processes to prediction-market trades (search not exhaustive).

---

## 6. Other biology/neuroscience analogies: drift-diffusion, honeybee collective decisions, epidemic spread

### Takeaway
The drift-diffusion model adds real content because it is mathematically the same object as Bayesian sequential testing of a binary state (logit belief = accumulated evidence), giving structure 2 of Q4 and a testable p^2(1-p)^2 variance shape. Honeybee stop-signal cross-inhibition (Seeley et al. 2012) is a model of two competing opinion populations reaching consensus; its testable content for markets is weak beyond "deadlock near 50%". Epidemic (SIR) models of information spread are mostly metaphor here except as the mechanism behind a Hawkes kernel.

### Cited Findings
- Seeley et al. (2012), "Stop signals provide cross inhibition in collective decision-making by honeybee swarms," Science 335:108-111: scouts committed to one site deliver stop signals (head-butt buzz) mainly to scouts of the rival site; an analytic model (Hogan, Marshall) shows cross inhibition solves deadlock between equal sites; indiscriminate or absent stop signals leave the swarm split; inhibition strength proportional to group size — [Seeley et al. PDF](https://www.shoalsmarinelaboratory.org/sites/default/files/media/2026-02/Seeley%20et%20al.%202011_SML164.pdf); [Cornell news](https://news.cornell.edu/node/271186); [Bristol news](https://bristol.ac.uk/news/2011/8105.html). DOI conflict: library record 10.1126/science.1210361 vs PDF line 10.1126/science.1211600 — unresolved.
- Ratcliff (1978), "A theory of memory retrieval," Psychological Review 85:59-108 (drift-diffusion model) — UNVERIFIED (not fetched).
- UNVERIFIED (textbook): DDM accumulates evidence dx = v dt + s dW to bounds ±a; for two hypotheses with Gaussian evidence, the log-likelihood ratio is such an accumulator and the posterior is the logistic of it (SPRT; Wald). Hence DDM <-> Shiryaev filter <-> constant-vol logit diffusion.
- Epidemic/SIR models of information spread: no primary source verified in this session.

### Inferences
- DDM gives a substantive prediction distinct from WF: if the price is a Bayesian posterior updated by Gaussian news flow, logit increments have constant variance (structure 2), so Var(Delta logit p) flat by bucket and Var(Delta p) proportional to p^2(1-p)^2. Collapsing-bound DDMs (urgency signals) are the analogue of a deadline (tau -> 0), paralleling the digital option's 1/tau clock.
- Honeybee cross-inhibition maps onto two opposing trader camps; the Hogan-Marshall model's deadlock at equal-quality sites would predict extra persistence (slow movement) near 50c and fast runs away from it once one side leads. This is a mean-field opinion-dynamics prediction; on this panel it would show up as positive autocorrelation of Delta p away from 50c. I rate it metaphor-plus: testable but not tied to a calibrated-martingale price, and it implies predictable drift, i.e., a calibration violation.
- SIR spread: its only clean use is as the shape of the Hawkes kernel (rise-then-decay of attention after a news shock); as a price model it adds no martingale-consistent structure.

### Gaps
- Ratcliff (1978) and Hogan-Marshall model equations not read.
- No source found applying honeybee consensus or SIR models to prediction-market prices.

---

## 7. Discriminating predictions on this data (variance-by-price shape, clocks, drift, tails)

### Takeaway
At equal time-to-resolution, the three candidate families predict different variance-by-price shapes in xi units: WF predicts xi-variance rising toward the edges (U-shape, ~2.8x at 5c/95c vs 50c), the digital-option model predicts flat, and constant-vol logit (Bayesian/DDM, Dalen) predicts an inverted U (~0.54x at 5c/95c). The reported hump (peak ~1.39 in 50-80c, lower at extremes) rejects WF in favour of something at least as edge-damped as the digital model, i.e., between digital and logit, but bucket composition by tau, strike type, and the 1c tick must be controlled before concluding. A sharper discriminant is the clock: Var(Delta p | p) scales like 1/tau under the digital model and is tau-free under WF and logit.

### Cited Findings
- Price-variance forms: WF p(1-p)/N_e (Feder et al. neutral sigma_n^2 = 2 xi(1-xi) Delta t) — [Feder et al.](https://ar5iv.arxiv.org/html/1302.0452); logit-diffusion (p(1-p))^2 sigma_b^2 — [Dalen 2025](https://arxiv.org/html/2510.15205v2); Brownian digital B = 1 - Phi((l - Y_t - mu(T-t))/(sigma sqrt(T-t))) — [Clayton 2019](https://ar5iv.labs.arxiv.org/html/1907.01576).
- Model-free calibration identity: E[(Delta p)^2 - (p_t(1-p_t) - p_{t+1}(1-p_{t+1}))] = 0 — [Augenblick & Rabin via search snippet / Augenblick-Lazarus](https://arxiv.org/pdf/2109.09871v4).

### Inferences (my derivations; numbers computed with Python's NormalDist)
- Instantaneous price variance at a common tau, normalized to 1 at p = 0.5:

  | p | WF p(1-p) | digital phi(Phi^-1 p)^2 | logit p^2(1-p)^2 | xi-var under WF | xi-var under logit |
  |---|---|---|---|---|---|
  | 0.02/0.98 | 0.078 | 0.015 | 0.006 | 5.32 | 0.42 |
  | 0.05/0.95 | 0.190 | 0.067 | 0.036 | 2.84 | 0.54 |
  | 0.10/0.90 | 0.360 | 0.194 | 0.130 | 1.86 | 0.67 |
  | 0.20/0.80 | 0.640 | 0.492 | 0.410 | 1.30 | 0.83 |
  | 0.30 | 0.840 | 0.760 | 0.706 | 1.11 | 0.93 |
  | 0.65 | 0.910 | 0.862 | 0.828 | 1.06 | 0.96 |
  | 0.50 | 1 | 1 | 1 | 1 | 1 |

  ("xi-var" = predicted variance of the thesis's xi relative to 50c, i.e., model price variance divided by the digital model's; digital itself is flat at 1.) Near the boundary phi(Phi^-1(p))^2 ~ 2 p^2 ln(1/p), so the digital model sits between WF (elasticity 1 in p(1-p)) and logit (elasticity 2).
- Nested test: regress log (Delta p)^2 on log[p(1-p)] and log tau (contract fixed effects, p measured at start of interval, interior prices only, e.g. 3c-97c). Predictions: WF slope on log p(1-p) = 1 and on log tau = 0; logit slope = 2 and 0; digital slope ~2 minus a log correction (local elasticity of phi(Phi^-1 p)^2 w.r.t. p(1-p) at p = 0.1 is about 1.6, approaching 2 slowly) and slope on log tau = -1. Use squared-increment regression with robust SEs or Gaussian QMLE; with kurtosis 7, a log-absolute-increment regression is more robust.
- The observed hump (interior > 1, edges < 1 in xi units) is the opposite of WF's U-shape, so WF with constant N_e is rejected as the price-dynamics model for this panel. It is directionally consistent with logit-type (Bayesian learning of a binary state) or with microstructure damping at the edges (1c tick and thin books make moves at 3c or 97c mechanically small; Dalen also notes spreads compress near boundaries). These two explanations differ in whether the effect scales with tick size relative to p(1-p); test by excluding moves of exactly one tick or by using mid-quote changes.
- Asymmetry: all three families are symmetric in p <-> 1-p (digital up to a small -sigma^2 tau/2 term in d2). A peak in 50-80c but not 20-50c is therefore not explained by any of them; candidates are (i) composition (which contract types and tau sit in 50-80c), (ii) lognormal skew of the underlying stock with downside jumps, (iii) touch contracts. Recompute the bucket profile separately by contract type and by tau tercile before interpreting.
- Touch contracts: for a one-touch barrier on driftless Brownian X with distance a_t to the barrier, the reflection principle gives p = 2 Phi(-a_t/(sigma sqrt tau)) (UNVERIFIED textbook reflection principle). Then a_t/(sigma sqrt tau) = -Phi^-1(p/2), so the correct linearizing standardization is Delta[Phi^-1(p/2) sqrt(tau)], not Delta[Phi^-1(p) sqrt(tau)]. Applying the European-digital transform to touch contracts introduces a deterministic Itô drift and mis-scaled variance; this may account for the reported "touch contracts drift" before any economic explanation. Check: recompute xi for touch contracts with p/2 and see if drift disappears. Also the FIT mean test (Q2) on Delta p / sqrt(p(1-p)) is drift-free under any martingale and serves as a transform-free check.
- Fat tails (excess kurtosis ~7): WF and constant-vol logit/digital diffusions give Gaussian increments conditional on p and tau; unconditional kurtosis can come only from mixing over (p, tau, contract) or from jumps/clustering. Decompose: (a) kurtosis of xi within narrow (p, tau) cells (mixing removed); (b) kurtosis vs aggregation horizon (iid jumps decay ~1/h, Hawkes clustering slower); (c) Dalen-style EM jump/diffusion separation; (d) Hawkes branching ratio on trade times.
- Calibration level (independent of shape): pooled Augenblick-Rabin excess movement on Delta p, and Sum over remaining life of (Delta p)^2 vs p_t(1-p_t) at each start date (expected realized quadratic variation to resolution must equal p_t(1-p_t) for a calibrated contract that resolves). Var(xi) ~ 1.02 says the digital model's level is about right; the AR test checks it without needing the stock's implied vol.
- Estimation with short noisy series: per-contract parameters (N_e, sigma_b, s) are poorly identified at L ~ 20-40 with kurtosis 7; follow WFABC's design of pooling a shared scale across contracts (here: across contracts on the same company or same ladder) and estimating contract-level drift as deviations, with filtering of microstructure noise first (Dalen's Kalman step) — inference, combining [WFABC](https://arxiv.org/pdf/1409.8529) and [Dalen](https://arxiv.org/html/2510.15205v2).

### Gaps
- The bucket numbers (1.39 peak, kurtosis 7, Var 1.02) were supplied by the coordinator and not re-checked here.
- The shape comparisons above hold at equal tau; the actual bucket profile mixes tau, so a model-based comparison needs the regression design above run on the project data (not done; no local compute performed beyond the table).
- No published study found that fits WF/Jacobi vs logit vs digital variance shapes to prediction-market data; Dalen (2025) is the closest and its real-data results are thin.
