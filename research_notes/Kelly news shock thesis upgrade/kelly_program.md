# Bryan Kelly's research program and how a Polymarket news-shock thesis should be framed to serve it

Scope note: I could not extract the NBER w35093 PDF text in this session (binary PDF, no local PDF tools), so paper-level numbers come from the NBER abstract page, the authors' own VoxEU/CEPR column, and Kelly's July 2026 companion paper (Scaling Point-in-Time Language Models), which spells out the same MSRR procedure. Items taken only from the user's own thesis draft (`paper/thesis.tex`) are labeled as such and still need checking against the w35093 PDF.

## Q1. What "The Inefficient Pricing of News" finds, and how it does it

### Takeaway
The paper exists. It is NBER WP 35093 (April 2026, revised May 2026) by Didisheim, Kelly, Pourmohammadi and Tian, and also SSRN 6540399. It shows that about 8–10% of news-embedding variation is predictable from firm characteristics. A long-short portfolio on the residual ("pure news" / news shock) earns an out-of-sample Sharpe ratio of about 3.1, which beats every JKP anomaly (the best single one is about 1.4). The residual still predicts returns up to 18 months ahead. About 60% of the effect is underreaction (negative-tone and quantitative topics) and the rest is overreaction (high-attention and ambiguous topics). The paper's horizon is monthly, not daily.

### Cited Findings
- Title, authors, series and date: "The Inefficient Pricing of News," Antoine Didisheim, Bryan T. Kelly, Mohammad Pourmohammadi, Hanqing Tian, NBER Working Paper 35093, DOI 10.3386/w35093, issued April 2026 with a revision dated May 2026 — [NBER](https://www.nber.org/papers/w35093); also indexed at [IDEAS/RePEc](https://ideas.repec.org/p/nbr/nberwo/35093.html)
- Also listed as SSRN 6540399, with the title shown in some Google Scholar listings as "The Inefficient Pricing of News Shocks." I did not see the SSRN page itself, so treat this as unverified — [search result summary citing Scholar](https://scholar.google.com/citations?user=W31YUyEAAAAJ&hl=en)
- The paper is listed as a working paper on Kelly's own site — [bryankellyacademic.org](https://www.bryankellyacademic.org/)
- Abstract claims: "News itself is highly predictable by prevailing stock characteristics, which complicates inferences about market efficiency." Once purged, "pure news" more than doubles the monthly return predictive power of raw news and significantly predicts returns up to 18 months ahead. The anomaly's magnitude and longevity exceed those of every anomaly in the Jensen et al. (2022) universe. The paper builds on Chen et al. (2026) — [NBER](https://www.nber.org/papers/w35093)
- Mechanism, per the abstract: the anomaly "derives from negative-tone and quantitative topics to which investors underreact and from high-attention and ambiguous topics to which investors overreact" — [NBER](https://www.nber.org/papers/w35093)
- Data: about 6.7 million Reuters articles on US-listed firms, 1996–2022, each converted to an LLM representation — [VoxEU column](https://cepr.org/index%2Ephp/voxeu/columns/inefficient-pricing-news)
- Residualization: the embedding is regressed on standard firm characteristics from the JKP anomaly catalogue (size, valuation, profitability, past returns, etc.). The fitted part is "predictable news" and the residual is "pure news." "Roughly 8-10% of the variation in news language is predictable from firm characteristics," and that share rises over time. The predictable component carries almost no return predictability — [VoxEU column](https://cepr.org/index%2Ephp/voxeu/columns/inefficient-pricing-news)
- Headline number: "A long-short portfolio formed on this residual delivers an out-of-sample Sharpe ratio of about 3.1 over our sample." Benchmarks are the S&P 500 at about 0.4 and the best single JKP anomaly (of 132) at about 1.4. The ex-post optimal combination of all 132 anomalies still falls short — [VoxEU column](https://cepr.org/index%2Ephp/voxeu/columns/inefficient-pricing-news)
- Horizon of absorption: "The strategy retains statistically significant returns even when implementation is delayed by more than a year," which is beyond where post-earnings-announcement drift usually fades. The authors argue Chen et al. (2026) understate the inefficiency "by roughly an order of magnitude" — [VoxEU column](https://cepr.org/index%2Ephp/voxeu/columns/inefficient-pricing-news)
- Decomposition: "roughly 60% of the inefficiency comes from underreaction and the remainder from overreaction." An interpretability tool splits the signal into about 5,000 narrow themes. Underreaction topics include negative guidance, clinical-trial readouts, recalls and aircraft orders, linked to Hong et al. (2000) and Tetlock et al. (2008). Overreaction topics include bailout headlines and COVID-response stories, linked to Fang & Peress (2009) and Augenblick et al. (2025) on limited attention and noisy signals — [VoxEU column](https://cepr.org/index%2Ephp/voxeu/columns/inefficient-pricing-news)
- Limits to arbitrage are not discussed in the column, and complexity appears only through "dense numerical content" — [VoxEU column](https://cepr.org/index%2Ephp/voxeu/columns/inefficient-pricing-news)
- Lookahead robustness: the result is re-run with chronologically consistent LLMs (He et al. 2025). Sharpe ratios fall because those models are smaller, but the conclusion holds. Model capacity matters: BERT-style models capture only part of the anomaly, larger open-weight models capture more, and a frontier model captures the most — [VoxEU column](https://cepr.org/index%2Ephp/voxeu/columns/inefficient-pricing-news); confirmed by [Kelly, Malamud, Schwab, Xu (2026), arXiv 2607.11889](https://arxiv.org/html/2607.11889v2)
- Policy angle: "financial regulation needs to consider access to information … as well as processing capacity," and the column asks "does equal access to processing capacity now matter too?" — [VoxEU column](https://cepr.org/index%2Ephp/voxeu/columns/inefficient-pricing-news)
- **MSRR (Maximum Sharpe Ratio Regression)**, as written in Kelly's companion paper, which uses the same pipeline. Build one base portfolio per embedding dimension, F_t = E_{t-1}ᵀ R_t. Choose weights λ̂ = argmin_λ (1/T) Σ_u (1 − λᵀF_u)² + z‖λ‖². Trade π_t = E_t λ̂_t(z). Estimate on an expanding window with a 12-month initial period, scale each z's strategy to 10% target volatility, and equally weight across a z grid instead of picking one z. Embeddings are averaged daily, then monthly at the stock level, and residualized on JKP characteristics, a step the authors say also reduces embedding anisotropy — [Kelly, Malamud, Schwab, Xu, "Scaling Point-in-Time Language Models," arXiv 2607.11889v2, July 2026](https://arxiv.org/html/2607.11889v2); also [NBER w35247](https://www.nber.org/system/files/working_papers/w35247/w35247.pdf)
- A third-party description agrees that the authors "construct a long-short equity strategy ('MSRR') that trades on the residual … of LLM-derived news-article embeddings after purging the embeddings of content predictable from standard stock characteristics" — search summary of citing work, [arXiv 2607.11889](https://arxiv.org/pdf/2607.11889)
- Raw-news Sharpe of about 1.1 and the 2,560-dimensional embedding appear only in the user's thesis draft (`paper/thesis.tex` lines 42 and 59). I could not confirm either from a primary page — UNVERIFIED

### Inferences
- The unpenalized MSRR solution is b = (FᵀF)⁻¹Fᵀ1, the Britten-Jones (1999) regression-of-ones form of the tangency portfolio. The ridge penalty is what makes it usable when there are more dimensions than periods. The thesis's MSRR formula (thesis.tex line 441–447) matches Kelly's objective. The difference is that Kelly averages over a z grid with vol-targeting instead of choosing a single λ, and the thesis should copy that ensemble step.
- The original effect is a *monthly* rebalanced, slow-moving anomaly that persists for more than 12 months. A 24-hour Polymarket test asks a different question, namely whether a market with explicit probabilities absorbs the news shock within a day. A null at 24h is therefore not a contradiction of Kelly. It fits a story where prediction markets are fast (or simply noisy). The thesis should say this explicitly, not present the 24h null as "the Kelly result fails."
- The 60/40 underreaction/overreaction split suggests a natural test in Polymarket: split the news shock by topic tone or quantitativeness and check signs separately. With 34–61 days, though, this is very underpowered.

### Gaps
- Exact Sharpe standard errors, t-stats, embedding model and dimension, daily vs monthly sample results, and the precise characteristic set in w35093 are unknown because the PDF could not be parsed. The user should read Sections 2–4 of the PDF directly.
- Whether w35093 itself contains a "future research" paragraph that names other markets is unknown. The VoxEU column names none.

## Q2. Kelly's related work: verified titles, authors, venues, and key claims

### Takeaway
Kelly's program has four strands. The first is high-dimensional ML for expected returns with a "virtue of complexity" (ridge-regularized, over-parameterized models). The second is news text as data (topic and narrative factors, then LLM embeddings). The third is characteristics-as-covariances factor models (IPCA). The fourth is option-implied information. All four judge results by out-of-sample portfolio Sharpe ratios.

### Cited Findings (venue and coauthors from Kelly's own publication list unless noted)
- Kelly, Malamud, Zhou, "The Virtue of Complexity in Return Prediction," *Journal of Finance* 79(1), 2024, pp. 459–503, DOI 10.1111/jofi.13298. NBER w30217 (July 2022), CEPR DP17194 — [EconPapers](https://econpapers.repec.org/RePEc:bla:jfinan:v:79:y:2024:i:1:p:459-503); [Kelly site](https://www.bryankellyacademic.org/)
  - Claim: when parameters outnumber observations, out-of-sample R² and optimal-portfolio Sharpe ratios generally rise with parameterization even with minimal regularization. High-complexity models produced out-of-sample gains largely by predicting recessions — [CEPR DP17194 abstract via EconPapers](https://econpapers.repec.org/RePEc:cpr:ceprdp:17194)
- Kelly & Xiu, "Financial Machine Learning," *Foundations and Trends in Finance*, 2023; NBER w31502 — [Kelly site](https://www.bryankellyacademic.org/); [NBER PDF](https://www.nber.org/system/files/working_papers/w31502/w31502.pdf)
- IPCA: Kelly, Pruitt, Su, "Characteristics Are Covariances: A Unified Model of Risk and Return," *Journal of Financial Economics*, 2019. Kelly's site also lists "Instrumented Principal Component Analysis" (Pruitt, Su) as a working paper — [Kelly site](https://www.bryankellyacademic.org/)
- Kelly, Manela, Moreira, "Text Selection," *Journal of Business & Economic Statistics*, 2021 — [Kelly site](https://www.bryankellyacademic.org/)
- Bybee, Kelly, Manela, Xiu, "Business News and Business Cycles," *Journal of Finance*, 2024 — [Kelly site](https://www.bryankellyacademic.org/)
- Bybee, Kelly, Su, "Narrative Asset Pricing: Interpretable Systematic Risk Factors from News Text," *Review of Financial Studies*, 2023 — [Kelly site](https://www.bryankellyacademic.org/)
- Gentzkow, Kelly, Taddy, "Text as Data," *Journal of Economic Literature*, 2019 — [Kelly site](https://www.bryankellyacademic.org/)
- Ke, Kelly, Xiu, "Enhancing Investment Decisions with Sentiment Analysis: A Probabilistic Ranking Framework" (formerly "Predicting Returns with Text Data"), *JASA* (year not listed on the site) — [Kelly site](https://www.bryankellyacademic.org/)
- Chen, Kelly, Xiu, "Expected Returns and Large Language Models," working paper, SSRN 4416687, SSRN date 22 Nov 2022 (other sources cite 2023). It extracts contextualized LLM representations of news text to predict the cross-section of returns, with quintile long-short portfolios and evidence from global markets. A Booth summary says speed advantages can outweigh differences in model capacity — [SSRN](https://ssrn.com/abstract=4416687); [Xiu slides](https://dachxiu.chicagobooth.edu/download/news_2025.pdf); [Kelly site](https://www.bryankellyacademic.org/). This is plausibly the "Chen et al. (2026)" that w35093 builds on. That identification is an inference I could not confirm.
- Gu, Kelly, Xiu, "Empirical Asset Pricing via Machine Learning," *RFS*, 2020 — [Kelly site](https://www.bryankellyacademic.org/)
- Jensen, Kelly, Pedersen, "Is There a Replication Crisis in Finance?," *Journal of Finance*, 2023, the source of the JKP characteristics and anomaly universe used in w35093 — [Kelly site](https://www.bryankellyacademic.org/)
- Kelly, Malamud, Schwab, Xu, "Scaling Point-in-Time Language Models," NeurIPS (per Kelly's site), arXiv 2607.11889 (July 2026), NBER w35247. It reports MSRR Sharpe of about 0.7 for ChronoGPT-base and about 1.0–1.5 for PIT-4B variants, 2014–2020, on Dow Jones Newswire — [arXiv](https://arxiv.org/html/2607.11889v2)
- Other 2025–26 working papers on the site (years not shown): "Complex Modern Portfolio Theory," "Understanding the Virtue of Complexity," "The Virtue of Complexity Everywhere," "Artificial Intelligence Asset Pricing Models," "APT or 'AIPT'? The Surprising Dominance of Large Factor Models," "Behavioral Impulse Responses," "The Power of the Common Task Framework." Recent publications include "Universal Portfolio Shrinkage" (RFS) and "Machine Learning and the Implementable Efficient Frontier" (RFS) — [Kelly site](https://www.bryankellyacademic.org/)

### Inferences
- The thesis's machinery maps onto three Kelly strands. Embeddings follow text-as-data and LLM returns. Residualizing on characteristics follows JKP and IPCA. MSRR with ridge on 2,560 signals and few days is a direct virtue-of-complexity setting with P ≫ T. The thesis should cite VoC as the justification for running a 2,560-weight ridge on about 30–60 training days rather than apologizing for it.
- "Behavioral Impulse Responses" (Kelly, Malamud, Siriwardane, Wu) sounds closely related to the speed-of-absorption framing, but I did not read it. Check it before citing.

### Gaps
- I did not open the JFE page for IPCA or the JBES page for Text Selection. Venues come from Kelly's own CV page only.
- The publication years of the JASA, RFS and NeurIPS items are not shown on Kelly's site.

## Q3. Which open questions in Kelly's program a prediction-market application addresses

### Takeaway
Kelly's text-and-news papers ask how fast and how completely markets process news, and they attribute slow processing to underreaction, attention and processing capacity. They do not name prediction markets as future work. The cleanest "natural extension" framing is that a Polymarket contract is a market where the payoff is an explicit probability of a single event, so it isolates information processing from risk premia and discount-rate noise. The 24h horizon then measures the *speed* margin that the stock paper (monthly, more than 12 months of persistence) cannot see.

### Cited Findings
- The stated open question in w35093 is market efficiency with respect to news text. Characteristics predict news, "which complicates inferences about market efficiency" — [NBER](https://www.nber.org/papers/w35093)
- The proposed mechanisms are underreaction to negative and quantitative topics (slow processing) and overreaction to high-attention and ambiguous topics (limited attention) — [VoxEU](https://cepr.org/index%2Ephp/voxeu/columns/inefficient-pricing-news)
- The processing-capacity question ("does equal access to processing capacity now matter too?") — [VoxEU](https://cepr.org/index%2Ephp/voxeu/columns/inefficient-pricing-news)
- Kelly's companion LLM paper names future work: "broader evidence across tasks and domains remains an important direction for future work," because its asset-pricing evidence uses a single dataset and a single portfolio framework — [arXiv 2607.11889](https://arxiv.org/html/2607.11889v2)
- Chen-Kelly-Xiu emphasize short-horizon predictability and model speed ("speed advantages … can outweigh differences in language model capacity") — [search summary of Xiu/Booth materials](https://dachxiu.chicagobooth.edu/download/news_2025.pdf)

### Inferences
- Recommended framing, which is an inference and not a quote: "Kelly et al. show stocks under-process the residual content of news over months. Polymarket company contracts state a probability directly, trade around the clock, and have no dividend or discount-rate component. If news shocks predict their 24h moves, the inefficiency extends to explicit-probability markets. If they do not (our result), either these markets absorb news within a day or the sample is too thin to tell, and the 58% pass-through of the stock's own move favors partial, noisy absorption over fast efficiency."
- The thesis's 58% [0.36, 0.77] same-day pass-through result maps onto the underreaction channel. It is probably the most Kelly-relevant finding, because it is a measured *incomplete* reaction. Lead with it, not with the null Sharpe.
- The "broader evidence across domains" line from Kelly's 2026 paper is the closest primary-source hook for a new-market application.

### Gaps
- I found no Kelly text that explicitly names prediction markets, event contracts or betting markets as an open question.

## Q4. Inference standards, and what is convincing with 34–61 daily observations

### Takeaway
Kelly's papers judge signals by out-of-sample portfolio Sharpe ratios built with expanding windows, regularization averaged over a hyperparameter grid, and vol targeting. Their samples run to decades of monthly data or years of daily data. With 34–61 days, a daily Sharpe standard error is about 1/√T ≈ 0.13–0.17 per day (≈2–2.7 annualized). Nothing short of an enormous effect is detectable, so the result should be framed as a power-limited null with an upper bound.

### Cited Findings
- MSRR protocol: an expanding window with a 12-month initial period, a ridge z grid with each strategy scaled to 10% vol and equally weighted, and point-in-time embeddings to prevent lookahead. Out of sample is 2014–May 2020 — [arXiv 2607.11889](https://arxiv.org/html/2607.11889v2)
- w35093 uses 1996–2022 data, out-of-sample Sharpe, a significance test on delayed implementation, and robustness to chronologically consistent LLMs — [VoxEU](https://cepr.org/index%2Ephp/voxeu/columns/inefficient-pricing-news)
- VoC argues R² and Sharpe both matter: out-of-sample R² and portfolio Sharpe rise with complexity — [CEPR DP17194](https://econpapers.repec.org/RePEc:cpr:ceprdp:17194)
- The pooling precedent is JKP, "Is There a Replication Crisis in Finance?" (JF 2023), which evaluates 153 factors across 93 countries jointly — [Kelly site](https://www.bryankellyacademic.org/) for venue. The hierarchical Bayesian pooling detail comes from my prior knowledge of the paper and was not re-verified here — UNVERIFIED DETAIL
- The MSRR construction itself pools: one daily return aggregates the bet across all firms with news, F_t = E_{t-1}ᵀR_t, so the cross-section is pooled into each period — [arXiv 2607.11889](https://arxiv.org/html/2607.11889v2)

### Inferences
- Under iid returns the Sharpe SE is about √((1+SR²/2)/T). With T=61 and SR≈0, SE≈0.128/day, so a 95% CI is about ±0.25. This matches the width of the thesis's [−0.41, 0.08]. With T=34, SE≈0.17/day. To reject zero at 5%, the true daily Sharpe would need to be ≳0.25–0.35, which is ≈4–5.5 annualized. Kelly's own stock result is 3.1 annualized (≈0.2/day), so **even an effect as large as Kelly's would likely not be detectable** with 34–61 days. Put this power calculation in the thesis. It turns the null into a statement Kelly will respect.
- Two convincing alternatives with this sample: (a) report a minimum detectable effect and the CI upper bound in annualized terms next to Kelly's 3.1; (b) raise power by pooling at the contract-day level (panel regression of ξ on the MSRR score, with standard errors clustered by day and by company) rather than at the daily-portfolio level. This follows the "many assets jointly" logic of JKP and the cross-sectional aggregation in F_t.
- Match Kelly's protocol in the details he will check: average across a ridge grid with vol targeting rather than picking λ, keep strict point-in-time fits (the thesis already does this), and report raw vs predictable vs shock side by side, which is his headline comparison.

### Gaps
- I did not see Kelly's exact SE method for Sharpe (e.g., Lo 2002, bootstrap, Newey-West) in w35093.

## Q5. Kelly, his group, or AQR on prediction markets, event contracts, or option-implied information

### Takeaway
I found no paper by Kelly or his coauthors on prediction markets or event contracts. He does have a substantial option-implied-information strand. That strand is the right bridge, because a binary contract is a digital option, and the thesis's ξ = probit(P)·√τ is a digital-option-implied distance. AQR's only reported link to the space is Cliff Asness saying (Nov 2025) the firm is exploring sports betting.

### Cited Findings
- Kelly's options papers (venue and coauthors from his site): Büchner & Kelly, "A Factor Model for Option Returns," *JFE* 2022; Kelly, Pástor, Veronesi, "The Price of Political Uncertainty: Theory and Evidence from the Options Market," *JF* 2016; Kelly, Lustig, Van Nieuwerburgh, "Too-Systemic-to-Fail: What Option Markets Imply About Sector-Wide Government Guarantees," *AER* 2016; Kelly, Kuznetsov, Malamud, Xu, "Deep Learning from Implied Volatility Surfaces," *JIM*; Kelly, Gomez, Israelov, "Forecasting the Distribution of Option Returns," *JIM* 2024; Kelly, Manzo, Palhares, "Credit Implied Volatility," *FAJ* 2025 — [Kelly site](https://www.bryankellyacademic.org/)
- Kelly's publication list has no prediction-market paper — [Kelly site](https://www.bryankellyacademic.org/)
- Cliff Asness said AQR is weighing an expansion into sports betting (Bloomberg, 13 Nov 2025) — [Bloomberg Law](https://news.bloomberglaw.com/private-equity/cliff-asness-says-aqr-is-exploring-a-push-into-sports-betting); [Casino.org](https://www.casino.org/news/asness-says-aqr-hedge-fund-could-move-into-sports-betting/)
- An industry report says large hedge funds such as AQR mostly do not trade event contracts directly but use data from venues like Kalshi. The source text was truncated, so this is weak evidence — [ai-cio](https://www.ai-cio.com/?p=102989)

### Inferences
- Frame ξ as "Kelly–Pástor–Veronesi-style extraction of event probabilities from option-like prices": the Black-Scholes digital price N(d₂) inverted to a standardized distance. This ties the thesis's novel measure to his options strand instead of presenting it as ad hoc.
- AQR's interest in betting markets is a credible "why this matters to practitioners" line, but it rests on press reports only.

### Gaps
- I found no AQR white paper on prediction markets, and no evidence of Kelly speaking publicly about Polymarket or Kalshi.
