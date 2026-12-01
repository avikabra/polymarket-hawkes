---
marp: true
theme: default
paginate: true
style: |
  section { font-family: "Inter", sans-serif; padding: 44px 64px; color: #1b2430; }
  h1 { font-size: 44px; color: #14365d; margin: 0 0 22px 0; }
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
  section::before { content: "20"; position: absolute; font-size: 18px; color: #8a95a3; padding: 0; right: 40px; bottom: 24px; }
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
  .box { margin-top: 18px; font-size: 26px; font-weight: 700; color: #14365d; border-left: 6px solid #14365d; padding-left: 20px; }
  .cols { height: 545px; gap: 36px; }
  .chart { flex: none; width: 700px; }
  .chart svg { height: 540px; width: 700px; }
  .side { flex: 1; }
  .side li { font-size: 22px; margin-bottom: 14px; }
  h1 { font-size: 34px; }
---

# Trade 1: betting that contract prices catch up to the stock

<div class="cols">
<div class="chart">

<svg width="700" height="540" viewBox="0 14 520 424">
<line x1="90" y1="360.0" x2="500" y2="360.0" stroke="#1b2430" stroke-width="2"/>
<text x="82" y="365.0" font-size="15" fill="#5b6573" text-anchor="end">0%</text>
<line x1="90" y1="280.0" x2="500" y2="280.0" stroke="#e3e7ec" stroke-width="1"/>
<text x="82" y="285.0" font-size="15" fill="#5b6573" text-anchor="end">25%</text>
<line x1="90" y1="200.0" x2="500" y2="200.0" stroke="#e3e7ec" stroke-width="1"/>
<text x="82" y="205.0" font-size="15" fill="#5b6573" text-anchor="end">50%</text>
<line x1="90" y1="120.0" x2="500" y2="120.0" stroke="#e3e7ec" stroke-width="1"/>
<text x="82" y="125.0" font-size="15" fill="#5b6573" text-anchor="end">75%</text>
<line x1="90" y1="40.0" x2="500" y2="40.0" stroke="#e3e7ec" stroke-width="1"/>
<text x="82" y="45.0" font-size="15" fill="#5b6573" text-anchor="end">100%</text>
<line x1="90" y1="40" x2="500" y2="40" stroke="#c0392b" stroke-width="2" stroke-dasharray="7 5"/>
<text x="500" y="30" font-size="15" fill="#c0392b" text-anchor="end">Full catch-up</text>
<text x="20" y="200" font-size="17" fill="#2c3747" text-anchor="middle" transform="rotate(-90 20 200)">Gap closed within a day</text>
<rect x="135" y="54.5" width="64" height="305.5" fill="#14365d"/>
<line x1="167" y1="61.7" x2="167" y2="40.3" stroke="#1b2430" stroke-width="1.5"/>
<line x1="157" y1="61.7" x2="177" y2="61.7" stroke="#1b2430" stroke-width="1.5"/>
<line x1="157" y1="40.3" x2="177" y2="40.3" stroke="#1b2430" stroke-width="1.5"/>
<text x="209" y="59.5" font-size="18" font-weight="700" fill="#1b2430">95.46%</text>
<text x="167" y="392" font-size="18" font-weight="700" fill="#14365d" text-anchor="middle">Close-above contracts</text>
<text x="167" y="412" font-size="13" fill="#2c3747" text-anchor="middle">Pays $1 if the stock closes</text>
<text x="167" y="428" font-size="13" fill="#2c3747" text-anchor="middle">above a set price on the date.</text>
<rect x="325" y="107.0" width="64" height="253.0" fill="#14365d"/>
<line x1="357" y1="157.9" x2="357" y2="62.1" stroke="#1b2430" stroke-width="1.5"/>
<line x1="347" y1="157.9" x2="367" y2="157.9" stroke="#1b2430" stroke-width="1.5"/>
<line x1="347" y1="62.1" x2="367" y2="62.1" stroke="#1b2430" stroke-width="1.5"/>
<text x="399" y="112.0" font-size="18" font-weight="700" fill="#1b2430">79.05%</text>
<text x="357" y="392" font-size="18" font-weight="700" fill="#14365d" text-anchor="middle">Touch contracts</text>
<text x="357" y="412" font-size="13" fill="#2c3747" text-anchor="middle">Pays $1 if the stock reaches</text>
<text x="357" y="428" font-size="13" fill="#2c3747" text-anchor="middle">a set price before the date.</text>
</svg>
</div>
<div class="side">
<ul>
<li>Most of the gap between a contract's price and the price the stock implies closed within a day.</li>
<li>We bet that the rest of the gap between touch contract prices and the stock would close the next day.</li>
<li><b>This bet earned a Sharpe ratio of 0.25 a day before trading costs.</b></li>
<li>Trading costs are the 0.89¢ we paid per trade to buy at the ask and sell at the bid. After these costs the Sharpe ratio was 0.03 a day over 29 test days.</li>
</ul>
</div>
</div>

<div class="trk">Results &rsaquo; <b>Trade 1: catching up to the stock</b></div>
