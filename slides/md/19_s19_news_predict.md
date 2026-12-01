---
marp: true
theme: default
paginate: true
style: |
  section { font-family: "Inter", sans-serif; padding: 44px 64px; color: #1b2430; }
  h1 { font-size: 33px; color: #14365d; margin: 0 0 22px 0; }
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
  section::before { content: "19"; position: absolute; font-size: 18px; color: #8a95a3; padding: 0; right: 40px; bottom: 24px; }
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
  h1 { font-size: 30px !important; }
  .chart { flex: none; width: 650px; }
  .cols { height: 545px; gap: 36px; }
  .side li { font-size: 22px; margin-bottom: 16px; }
---

# Does a company's news shock predict how its Polymarket contracts move?

<div class="cols">
<div class="chart">

<svg width="650" height="525" viewBox="0 0 580 468">
<line x1="70" y1="440.0" x2="510" y2="440.0" stroke="#e3e7ec" stroke-width="1"/>
<text x="62" y="445.0" font-size="15" fill="#5b6573" text-anchor="end">−0.60</text>
<line x1="70" y1="335.0" x2="510" y2="335.0" stroke="#e3e7ec" stroke-width="1"/>
<text x="62" y="340.0" font-size="15" fill="#5b6573" text-anchor="end">−0.30</text>
<line x1="70" y1="230.0" x2="510" y2="230.0" stroke="#1b2430" stroke-width="2"/>
<text x="62" y="235.0" font-size="15" fill="#5b6573" text-anchor="end">0.00</text>
<line x1="70" y1="125.0" x2="510" y2="125.0" stroke="#e3e7ec" stroke-width="1"/>
<text x="62" y="130.0" font-size="15" fill="#5b6573" text-anchor="end">0.30</text>
<line x1="70" y1="20.0" x2="510" y2="20.0" stroke="#e3e7ec" stroke-width="1"/>
<text x="62" y="25.0" font-size="15" fill="#5b6573" text-anchor="end">0.60</text>
<text x="518" y="411.4" font-size="15" fill="#5b6573">-8.00</text>
<text x="518" y="323.2" font-size="15" fill="#5b6573">-4.00</text>
<text x="518" y="235.0" font-size="15" fill="#5b6573">0.00</text>
<text x="518" y="146.8" font-size="15" fill="#5b6573">4.00</text>
<text x="518" y="58.6" font-size="15" fill="#5b6573">8.00</text>
<text x="18" y="230" font-size="17" fill="#2c3747" text-anchor="middle" transform="rotate(-90 18 230)">Daily Sharpe ratio</text>
<text x="568" y="230" font-size="17" fill="#2c3747" text-anchor="middle" transform="rotate(90 568 230)">Yearly Sharpe ratio</text>
<rect x="111" y="230.0" width="64" height="49.0" fill="#14365d"/>
<line x1="143" y1="191.5" x2="143" y2="377.0" stroke="#1b2430" stroke-width="1.5"/>
<line x1="133" y1="377.0" x2="153" y2="377.0" stroke="#1b2430" stroke-width="1.5"/>
<line x1="133" y1="191.5" x2="153" y2="191.5" stroke="#1b2430" stroke-width="1.5"/>
<text x="143" y="163.5" font-size="16" font-weight="700" fill="#1b2430" text-anchor="middle">−0.14 daily</text>
<text x="143" y="182.5" font-size="15" fill="#5b6573" text-anchor="middle">−2.22 yearly</text>
<text x="143" y="462" font-size="18" font-weight="700" fill="#14365d" text-anchor="middle">News shock</text>
<rect x="258" y="198.5" width="64" height="31.5" fill="#9fb3cc"/>
<line x1="290" y1="114.5" x2="290" y2="289.5" stroke="#1b2430" stroke-width="1.5"/>
<line x1="280" y1="289.5" x2="300" y2="289.5" stroke="#1b2430" stroke-width="1.5"/>
<line x1="280" y1="114.5" x2="300" y2="114.5" stroke="#1b2430" stroke-width="1.5"/>
<text x="290" y="86.5" font-size="16" font-weight="700" fill="#1b2430" text-anchor="middle">0.09 daily</text>
<text x="290" y="105.5" font-size="15" fill="#5b6573" text-anchor="middle">1.47 yearly</text>
<text x="290" y="462" font-size="18" font-weight="700" fill="#14365d" text-anchor="middle">Raw news</text>
<rect x="405" y="202.0" width="64" height="28.0" fill="#9fb3cc"/>
<line x1="437" y1="125.0" x2="437" y2="296.5" stroke="#1b2430" stroke-width="1.5"/>
<line x1="427" y1="296.5" x2="447" y2="296.5" stroke="#1b2430" stroke-width="1.5"/>
<line x1="427" y1="125.0" x2="447" y2="125.0" stroke="#1b2430" stroke-width="1.5"/>
<text x="437" y="97.0" font-size="16" font-weight="700" fill="#1b2430" text-anchor="middle">0.08 daily</text>
<text x="437" y="116.0" font-size="15" fill="#5b6573" text-anchor="middle">1.24 yearly</text>
<text x="437" y="462" font-size="18" font-weight="700" fill="#14365d" text-anchor="middle">Predictable news</text>
</svg>
</div>
<div class="side" style="justify-content:center">
<ul>
<li>Bets on each version of the news lost a little money on average.</li>
<li>Every 95% interval included zero.</li>
<li><b>The news shock bets earned a Sharpe ratio of −0.14 a day.</b></li>
</ul>
</div>
</div>

<div class="trk">Results &rsaquo; <b>Does a company's news shock predict how its Polymarket contracts move?</b></div>
