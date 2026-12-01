---
marp: true
theme: default
paginate: true
style: |
  section { font-family: "Inter", sans-serif; padding: 44px 64px; color: #1b2430; align-content: start; line-height: normal; }
  h1 { font-size: 42px; color: #14365d; padding-bottom: 0; border-bottom: none; margin: 0 0 14px 0; }
  section::after { display: none; }
  section::before { content: "22"; position: absolute; font-size: 18px; color: #8a95a3; padding: 0; right: 40px; bottom: 24px; }
  .trk { position: absolute; left: 64px; bottom: 20px; font-size: 16px; color: #5b6573; }
  .trk b { color: #14365d; }
  .row { display: flex; gap: 34px; align-items: stretch; height: 520px; }
  .g { flex: none; width: 700px; display: flex; align-items: center; gap: 14px; }
  .l { width: 290px; display: flex; flex-direction: column; gap: 14px; justify-content: flex-start; }
  .l h3, .r h3 { margin: 0; height: 24px; font-size: 20px; color: #14365d; }
  .card { flex: none; height: 157px; box-sizing: border-box; background: #eef3f9; border: 2px solid #14365d; border-radius: 8px; padding: 14px 16px; font-size: 20px; line-height: 1.3; display: flex; flex-direction: column; justify-content: center; position: relative; }
  .card b { color: #14365d; font-size: 22px; }
  .tag { position: absolute; top: 12px; right: 12px; background: #14365d; color: #fff; font-size: 16px; font-weight: 700; padding: 3px 12px; border-radius: 4px; }
  .tag.s { background: #fff; color: #14365d; border: 2px solid #14365d; padding: 1px 10px; }
  .coll { height: 80px; box-sizing: border-box; display: flex; align-items: center; background: #14365d; color: #fff; border-radius: 8px; padding: 14px 16px; font-size: 20px; font-weight: 700; line-height: 1.3; }
  .ar { flex: none; align-self: center; width: 44px; display: flex; align-items: center; justify-content: center; font-size: 46px; color: #14365d; }
  .r { flex: 1; display: flex; flex-direction: column; gap: 14px; justify-content: flex-start; }
  .out { flex: none; height: 110px; box-sizing: border-box; background: #eef3f9; border-left: 6px solid #9fb3cf; border-radius: 4px; padding: 10px 16px; font-size: 20px; line-height: 1.3; display: flex; flex-direction: column; justify-content: center; }
  .out span { color: #14365d; font-weight: 700; }
  .win { height: 64px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; background: #14365d; color: #fff; border-radius: 8px; padding: 14px 16px; font-size: 24px; font-weight: 700; text-align: center; }
  .o { flex: 1; display: flex; flex-direction: column; justify-content: center; }
  .o ul { margin: 0; padding-left: 24px; }
  .o li { font-size: 21px; line-height: 1.32; margin-bottom: 22px; }
---

# Trade 3: buying strikes priced out of order

<div class="row">
<div class="g">
<div class="l">
<h3>The mispricing</h3>
<div class="card"><span class="tag">BUY</span><b>Lower strike</b>cheaper price</div>
<div class="card"><span class="tag s">SELL</span><b>Higher strike</b>higher price</div>
<div class="coll">We collect the price gap up front.</div>
</div>
<div class="ar">&rarr;</div>
<div class="r">
<h3>What we keep at the contract date</h3>
<div class="out">Stock ends below both strikes<span>keep the price gap</span></div>
<div class="out">Stock ends between the strikes<span>keep $1 plus the price gap</span></div>
<div class="out">Stock ends above both strikes<span>keep the price gap</span></div>
<div class="win">Every outcome is a profit.</div>
</div>
</div>
<div class="o">
<ul>
<li>In 114 cases a contract with a higher strike traded above a contract with a lower strike on the same company and date.</li>
<li>Buying the lower strike and selling the higher one locks in a profit whatever the stock does.</li>
<li><b>All 114 trades were successful. They earned an average of 22.27¢ per $1 and $226.90 in total over ten months.</b></li>
<li>After costs, only this trade made money reliably.</li>
</ul>
</div>
</div>

<div class="trk">Results &rsaquo; <b>Trade 3: buying strikes priced out of order</b></div>
