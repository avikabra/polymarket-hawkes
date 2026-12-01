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
  section::before { content: "18"; position: absolute; font-size: 18px; color: #8a95a3; padding: 0; right: 40px; bottom: 24px; }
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
  .flow { display: flex; gap: 14px; align-items: stretch; margin-top: 30px; }
  .st { flex: 1; border: 2px solid #d9dee5; border-radius: 12px; padding: 22px 22px; }
  .st .sn { width: 34px; height: 34px; border-radius: 50%; background: #14365d; color: #fff; font-weight: 700; font-size: 19px; display: flex; align-items: center; justify-content: center; }
  .st .tt { font-size: 26px; font-weight: 700; color: #14365d; margin: 14px 0 12px 0; line-height: 1.2; }
  .st p { font-size: 20px; line-height: 1.35; margin: 0 0 10px 0; }
  .fa { align-self: center; font-size: 30px; font-weight: 700; color: #14365d; }
  .then { margin-top: 34px; font-size: 24px; font-weight: 700; color: #14365d; border-left: 6px solid #14365d; padding-left: 20px; }
  .box { margin-top: 18px; font-size: 26px; font-weight: 700; color: #14365d; border-left: 6px solid #14365d; padding-left: 20px; }
  .flow { margin-top: 44px; }
  .then { margin-top: 64px; }
---

# Setup of experiment

<div class="flow">
<div class="st"><div class="sn">1</div><div class="tt">Bet on the news</div>
<p>Each test day from Aug 28 to Oct 29, 2026 we bet on every company with news.</p>
<p>The bet followed the direction of the news.</p>
<p>We sold each bet a day later.</p></div>
<div class="fa">&rarr;</div>
<div class="st"><div class="sn">2</div><div class="tt">Score the bets</div>
<p>Money: profit per $1 bet.</p>
<p>Standardized move: each price move turned into the stock move that would cause it. Cheap and expensive contracts then count the same.</p></div>
<div class="fa">&rarr;</div>
<div class="st"><div class="sn">3</div><div class="tt">Compare three versions of the news</div>
<p>Raw news: the day's articles.</p>
<p>Predictable news: the part that company traits predict.</p>
<p>News shock: the rest.</p></div>
</div>

<div class="then">Then we model how Polymarket follows the stock and test three trades built on the model.</div>

<div class="trk">Results &rsaquo; <b>Setup of experiment</b></div>
