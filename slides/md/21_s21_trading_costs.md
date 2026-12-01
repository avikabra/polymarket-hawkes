---
marp: true
theme: default
paginate: true
style: |
  section { font-family: "Inter", sans-serif; padding: 44px 64px; color: #1b2430; }
  h1 { font-size: 42px; color: #14365d; margin: 0 0 22px 0; }
  math { font-family: "Latin Modern Math", "STIX Two Math", "Cambria Math", "Times New Roman", serif; font-size: 1.12em; }
  .cols { display: flex; gap: 40px; height: 520px; }
  .chart { flex: 1.1; display: flex; flex-direction: column; }
  .ct { font-size: 22px; font-weight: 700; color: #14365d; margin-bottom: 10px; }
  .plot { flex: 1; display: flex; }
  .yl { width: 30px; margin-right: 30px; flex: none; display: flex; align-items: center; justify-content: center; }
  .yl span { transform: rotate(-90deg); white-space: nowrap; font-size: 17px; color: #2c3747; }
  .area { flex: 1; position: relative; border-left: 2px solid #8a95a3; }
  .zero { position: absolute; left: 0; right: 0; top: 62%; border-top: 2px solid #1b2430; }
  .z0 { position: absolute; left: -26px; top: calc(62% - 12px); font-size: 17px; color: #2c3747; }
  .cats { position: absolute; left: 0; right: 0; top: 62%; display: flex; justify-content: space-around; }
  .cat { width: 130px; text-align: center; }
  .cat .v { font-size: 24px; font-weight: 700; color: #5b6573; margin-top: -40px; height: 40px; }
  .xl { display: flex; justify-content: space-around; margin-left: 62px; padding-top: 10px; border-top: 1px solid #d9dee5; }
  .xl div { width: 180px; text-align: center; font-size: 18px; font-weight: 700; color: #14365d; line-height: 1.25; }
  .xl div span { display: block; font-weight: 400; color: #2c3747; }
  .xa { text-align: center; margin-left: 62px; font-size: 16px; color: #5b6573; margin-top: 8px; }
  .side { flex: 1; display: flex; flex-direction: column; justify-content: center; }
  ul { margin: 0; padding-left: 24px; }
  li { font-size: 19px; line-height: 1.32; margin-bottom: 10px; }
  table { font-size: 18px; border-collapse: collapse; margin-top: 10px; }
  th { background: #14365d; color: #fff; text-align: left; padding: 5px 14px; }
  td { padding: 5px 14px; border-bottom: 1px solid #d9dee5; color: #5b6573; }
  td:first-child { color: #1b2430; font-weight: 700; }
  .trk { position: absolute; left: 64px; bottom: 20px; font-size: 16px; color: #5b6573; }
  .trk b { color: #14365d; }
  section { align-content: start; line-height: normal; }
  h1 { padding-bottom: 0; border-bottom: none; margin-bottom: 11px; }
  section::after { display: none; }
  section::before { content: "21"; position: absolute; font-size: 18px; color: #8a95a3; padding: 0; right: 40px; bottom: 24px; }
  svg text { font-family: "Inter", sans-serif; }
  .iv { display: block; font-size: 14px; color: #8a95a3; font-weight: 400; }
  td { vertical-align: top; }
  .side li { font-size: 19px; }
  .side li { font-size: 18px; margin-bottom: 6px; }
  .side td, .side th { padding: 4px 12px; }
  .iv { font-size: 13px; }

  svg text { font-family: "Inter", sans-serif; }
  .side li { font-size: 20px; margin-bottom: 12px; }
  .tb { flex: 1; display: flex; flex-direction: column; justify-content: center; }
  .tb table { font-size: 19px; width: 100%; margin-top: 0; }
  .tb td, .tb th { padding: 8px 14px; }
  .tb td.n, .tb th.n { text-align: right; }
  .chart { flex: 2.3; }
  .chart svg { height: 520px; width: auto; }
  .cols { height: 560px; }
  .big { font-size: 30px; font-weight: 700; color: #14365d; line-height: 1.3; border-left: 6px solid #14365d; padding-left: 20px; }
  .wide { height: 520px; display: flex; flex-direction: column; justify-content: center; }
  .wide li { font-size: 23px; margin-bottom: 14px; }
  .side li.s { font-size: 21px; }
  ul.t li { font-size: 18px; margin-bottom: 7px; }
  .box { margin-top: 18px; font-size: 26px; font-weight: 700; color: #14365d; border-left: 6px solid #14365d; padding-left: 20px; }
  .cols { height: 545px; gap: 36px; }
  .chart { flex: none; width: 680px; }
  .chart svg { height: 480px !important; width: 680px; }
  .side { flex: 1 !important; }
  ul.t li { font-size: 22px; margin-bottom: 11px; }
  ul.t li { font-size: 22px; line-height: 1.3; margin-bottom: 16px; }
  ul.g { margin-top: 12px; }
  .chart { width: 590px !important; }
  .chart svg { width: 590px !important; height: 440px !important; }
  .chart { margin-top: 60px; }
  .side { justify-content: center !important; }
---

# Trade 2: betting on mispriced contracts

<div class="cols">
<div class="chart">
<svg width="680" height="470" viewBox="0 8 620 424">
<line x1="70" y1="360" x2="520" y2="360" stroke="#e3e7ec" stroke-width="1"/>
<text x="62" y="365" font-size="15" fill="#5b6573" text-anchor="end">−0.60</text>
<line x1="70" y1="275" x2="520" y2="275" stroke="#e3e7ec" stroke-width="1"/>
<text x="62" y="280" font-size="15" fill="#5b6573" text-anchor="end">−0.30</text>
<line x1="70" y1="190" x2="520" y2="190" stroke="#1b2430" stroke-width="2"/>
<text x="62" y="195" font-size="15" fill="#5b6573" text-anchor="end">0.00</text>
<line x1="70" y1="105" x2="520" y2="105" stroke="#e3e7ec" stroke-width="1"/>
<text x="62" y="110" font-size="15" fill="#5b6573" text-anchor="end">0.30</text>
<line x1="70" y1="20" x2="520" y2="20" stroke="#e3e7ec" stroke-width="1"/>
<text x="62" y="25" font-size="15" fill="#5b6573" text-anchor="end">0.60</text>
<text x="528" y="338" font-size="15" fill="#5b6573">−8.00</text>
<text x="528" y="266" font-size="15" fill="#5b6573">−4.00</text>
<text x="528" y="195" font-size="15" fill="#5b6573">0.00</text>
<text x="528" y="124" font-size="15" fill="#5b6573">4.00</text>
<text x="528" y="52" font-size="15" fill="#5b6573">8.00</text>
<text x="18" y="190" font-size="17" fill="#2c3747" text-anchor="middle" transform="rotate(-90 18 190)">Daily Sharpe ratio after costs</text>
<text x="606" y="190" font-size="17" fill="#2c3747" text-anchor="middle" transform="rotate(90 606 190)">Yearly Sharpe ratio after costs</text>
<rect x="263" y="190.0" width="64" height="28.3" fill="#9fb3cc"/>
<line x1="295" y1="105.0" x2="295" y2="331.7" stroke="#1b2430" stroke-width="1.5"/>
<line x1="285" y1="105.0" x2="305" y2="105.0" stroke="#1b2430" stroke-width="1.5"/>
<line x1="285" y1="331.7" x2="305" y2="331.7" stroke="#1b2430" stroke-width="1.5"/>
<text x="295" y="79.0" font-size="16" font-weight="700" fill="#1b2430" text-anchor="middle">−0.10 daily</text>
<text x="295" y="97.0" font-size="15" fill="#5b6573" text-anchor="middle">−1.57 yearly</text>
<text x="295" y="400" font-size="18" font-weight="700" fill="#14365d" text-anchor="middle">Betting on mispriced contracts</text>
</svg>
</div>
<div class="side" style="flex:1.2">
<ul class="t">
<li>Our model pairs each contract with the price the stock would imply.</li>
<li>We bet against contracts whose market price was above that price and for contracts whose market price was below it.</li>
<li><b>After costs, this trade earned a Sharpe ratio of −0.10 per day.</b></li>
</ul>
</div>
</div>

<div class="trk">Results &rsaquo; <b>Trade 2: betting on mispriced contracts</b></div>
