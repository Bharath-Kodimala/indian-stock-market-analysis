const STORAGE_KEY = "indian-market-lab-paper-v1";
const FEE_RATE = 0.001;
let market;
let selected = null;

const $ = (id) => document.getElementById(id);
const money = (value) => new Intl.NumberFormat("en-IN", { style: "currency", currency: "INR", maximumFractionDigits: 2 }).format(Number(value));
const signedPct = (value) => `${value >= 0 ? "+" : ""}${Number(value).toFixed(2)}%`;
const cssSign = (value) => value > 0 ? "positive" : value < 0 ? "negative" : "neutral";
const safeText = (value) => String(value ?? "").replace(/[&<>"']/g, (char) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", "\"": "&quot;", "'": "&#39;" })[char]);

function loadAccount() {
  try {
    const parsed = JSON.parse(localStorage.getItem(STORAGE_KEY));
    if (parsed && Number.isFinite(parsed.cash) && Array.isArray(parsed.holdings) && Array.isArray(parsed.ledger)) return parsed;
  } catch (error) {
    console.warn("Paper account storage was invalid; using a fresh demo account.", error);
  }
  return { cash: 100000, holdings: {}, ledger: [] };
}
let account = loadAccount();

function saveAccount() {
  try { localStorage.setItem(STORAGE_KEY, JSON.stringify(account)); }
  catch (error) { showMessage("Could not save this browser's paper ledger. Check local storage settings.", true); }
  renderAccount();
}

function showMessage(message, isError = false) {
  const el = $("trade-message");
  el.textContent = message;
  el.className = `trade-message${isError ? " negative" : ""}`;
}

function quote(symbol) { return market.instruments.find((item) => item.symbol === symbol); }
function selectedSymbol() { return $("trade-symbol").value || selected || market.instruments[0].symbol; }

function stanceForTechnical(item) {
  if (item.change_pct >= 0.7 && item.rsi14 < 70) return "BULLISH";
  if (item.change_pct <= -0.7 && item.rsi14 > 30) return "BEARISH";
  return "NEUTRAL";
}

function roleReports(item) {
  const technical = stanceForTechnical(item);
  return [
    { name: "Market regime", stance: market.index.change_pct > 0.5 ? "BULLISH" : market.index.change_pct < -0.5 ? "BEARISH" : "NEUTRAL", note: `Synthetic index move ${signedPct(market.index.change_pct)}; fixture only.` },
    { name: "Technical", stance: technical, note: `Illustrative rule: daily change ${signedPct(item.change_pct)}, RSI ${item.rsi14}. Not validated.` },
    { name: "Fundamentals", stance: "UNAVAILABLE", note: "No dated company filings or financial statements are connected." },
    { name: "News / events", stance: "UNAVAILABLE", note: "No verified, timestamped headlines or exchange filings are connected." },
    { name: "Macro / sector", stance: "UNAVAILABLE", note: "No point-in-time RBI, MoSPI, or sector dataset is loaded." },
    { name: "Microstructure", stance: "UNAVAILABLE", note: "No entitled live bid/ask or order-book feed is connected." },
    { name: "Quant forecast", stance: "NO_TRADE", note: "No calibrated model or out-of-sample evaluation; no probability produced." },
    { name: "Risk reviewer", stance: "WARN", note: "Synthetic data and simplified fills make this unsuitable for decisions." },
    { name: "Coordinator", stance: "NO_TRADE", note: "Demo fixture plus missing sources: no real market stance." }
  ];
}

function renderAgents(item) {
  $("agent-cards").innerHTML = roleReports(item).map((report) => {
    const cls = report.stance.toLowerCase().replace(/[^a-z_]/g, "");
    return `<article class="agent-card"><h3>${safeText(report.name)}</h3><div class="stance stance-${cls}">${safeText(report.stance)}</div><p>${safeText(report.note)}</p></article>`;
  }).join("");
  $("regime-value").textContent = roleReports(item)[0].stance;
  $("regime-value").className = `stance-${roleReports(item)[0].stance.toLowerCase()}`;
}

function renderSparkline(values) {
  const width = 400, height = 50, pad = 3;
  const min = Math.min(...values), max = Math.max(...values), span = max - min || 1;
  const points = values.map((value, i) => `${(i / (values.length - 1)) * width},${height - pad - ((value - min) / span) * (height - 2 * pad)}`).join(" ");
  $("sparkline").innerHTML = `<svg viewBox="0 0 ${width} ${height}" role="img" aria-label="Synthetic demo price series"><polyline points="${points}" fill="none" stroke="#72b8ff" stroke-width="2.5" vector-effect="non-scaling-stroke"/></svg>`;
}

function selectInstrument(symbol) {
  selected = symbol;
  const item = quote(symbol);
  if (!item) return;
  $("selected-symbol").textContent = `${item.symbol} · ${item.name}`;
  $("selected-price").textContent = money(item.price);
  $("trade-symbol").value = item.symbol;
  renderAgents(item);
  document.querySelectorAll("tr[data-symbol]").forEach((row) => row.classList.toggle("selected", row.dataset.symbol === symbol));
  renderSparkline(item.sparkline);
  renderAccount();
}

function renderRealSnapshot(snapshot) {
  const status = $("real-status");
  const rows = $("real-rows");
  if (!snapshot || snapshot.synthetic) {
    status.textContent = "Unavailable: synthetic data cannot be displayed as a real snapshot.";
    rows.innerHTML = '<tr><td colspan="6" class="muted">No source-verifiable snapshot loaded.</td></tr>';
    return;
  }

  const instruments = snapshot.instruments || [];
  if (snapshot.data_status !== "AVAILABLE" || !instruments.length) {
    status.textContent = `Public snapshot unavailable${snapshot.as_of_ist ? ` · Last refresh: ${snapshot.as_of_ist}` : ""}`;
    rows.innerHTML = '<tr><td colspan="6" class="muted">No source-verifiable prices loaded. Demo paper trading remains unaffected.</td></tr>';
    return;
  }

  const sourceName = snapshot.source === "Public Yahoo chart fallback for NSE-listed symbols" ? "Public Yahoo fallback (.NS; delayed/unverified)" : "Public NSE snapshot";
  status.textContent = `${sourceName} · Refreshed ${snapshot.as_of_ist || "unknown time"} IST · Not guaranteed live`;
  rows.innerHTML = instruments.map((item) => `<tr><td class="symbol-cell"><strong>${safeText(item.symbol)}</strong><small>${safeText(item.name)}</small></td><td>${money(item.last_price)}</td><td class="${cssSign(item.change)}">${item.change == null ? "—" : signedPct(item.change / (item.previous_close || item.last_price) * 100)}</td><td class="${cssSign(item.change_pct)}">${item.change_pct == null ? "—" : signedPct(item.change_pct)}</td><td>${item.previous_close == null ? "—" : money(item.previous_close)}</td><td><a href="${safeText(item.source_url)}" target="_blank" rel="noreferrer">${item.source.startsWith("Public Yahoo") ? "Yahoo fallback" : "NSE public source"}</a></td></tr>`).join("");
}

function renderBacktests(backtests) {
  const status = $("backtest-status");
  const rows = $("backtest-rows");
  const footnote = $("backtest-footnote");
  const results = backtests.results || [];

  if (backtests.status !== "AVAILABLE" || !results.length) {
    status.textContent = `Backtest status: ${backtests.status || "UNAVAILABLE"}${backtests.as_of_ist ? ` · ${backtests.as_of_ist} IST` : ""}`;
    rows.innerHTML = '<tr><td colspan="6" class="muted">No completed five-strategy result is available. No live-promotion claim is made.</td></tr>';
    footnote.textContent = "Public/unverified source or insufficient history. The fixed replay must not be interpreted as an approved live strategy.";
    return;
  }

  status.textContent = `Fixed replay available · ${backtests.start_date || "?"} to ${backtests.end_date || "?"} · Source: public/delayed fallback`;
  rows.innerHTML = results.map((item) => `<tr><td><strong>${safeText(item.strategy)}</strong></td><td class="${cssSign(item.net_return_pct)}">${signedPct(item.net_return_pct)}</td><td>${signedPct(item.annualized_return_pct)}</td><td class="negative">${item.max_drawdown_pct.toFixed(2)}%</td><td>${item.trades}</td><td>${item.win_rate_pct.toFixed(2)}%</td></tr>`).join("");
  footnote.textContent = `${backtests.source_warning || "Public data warning."} Initial fixed replay has no untouched walk-forward approval. Fee model: ${(backtests.fee_rate_per_turnover * 100).toFixed(3)}% of turnover.`;
}

async function loadJson(relative, onSuccess, onError) {
  try {
    const response = await fetch(relative, { cache: "no-store" });
    if (!response.ok) throw new Error(`HTTP ${response.status} for ${relative}`);
    onSuccess(await response.json());
  } catch (error) {
    console.error(`Could not load ${relative}.`, error);
    onError(error);
  }
}

async function loadRealSnapshot() {
  await loadJson("data/real-market.json", renderRealSnapshot, () => {
    $("real-status").textContent = "Public snapshot unavailable";
    $("real-rows").innerHTML = '<tr><td colspan="6" class="muted">The snapshot could not be loaded. No substitute price was used.</td></tr>';
  });
}

async function loadBacktests() {
  await loadJson("data/backtest-results.json", renderBacktests, () => {
    $("backtest-status").textContent = "Backtest result unavailable";
    $("backtest-rows").innerHTML = '<tr><td colspan="6" class="muted">No completed backtest result is available.</td></tr>';
  });
}

function renderMarket() {
  $("demo-status").textContent = `${market.mode} · NOT LIVE`;
  $("demo-as-of").textContent = `Fixture timestamp: ${market.as_of_ist} · ${market.timezone}`;
  $("index-price").textContent = money(market.index.value);
  $("index-change").textContent = signedPct(market.index.change_pct);
  $("index-change").className = `change ${cssSign(market.index.change_pct)}`;
  $("quote-rows").innerHTML = market.instruments.map((item) => `<tr data-symbol="${safeText(item.symbol)}"><td class="symbol-cell"><strong>${safeText(item.symbol)}</strong><small>${safeText(item.name)}</small></td><td>${money(item.price)}</td><td class="${cssSign(item.change_pct)}">${signedPct(item.change_pct)}</td><td>${item.rsi14.toFixed(1)}</td><td>${new Intl.NumberFormat("en-IN").format(item.volume)}</td></tr>`).join("");
  $("trade-symbol").innerHTML = market.instruments.map((item) => `<option value="${safeText(item.symbol)}">${safeText(item.symbol)} · ${safeText(item.name)}</option>`).join("");
  document.querySelectorAll("tr[data-symbol]").forEach((row) => row.addEventListener("click", () => selectInstrument(row.dataset.symbol)));
  selectInstrument(market.instruments[0].symbol);
}

function renderAccount() {
  if (!market) return;
  const symbol = selectedSymbol();
  const qty = account.holdings[symbol] || 0;
  $("cash-value").textContent = money(account.cash);
  $("holding-value").textContent = `${qty} shares`;
  const portfolio = account.cash + Object.entries(account.holdings).reduce((sum, [key, count]) => sum + (quote(key)?.price || 0) * count, 0);
  $("portfolio-value").textContent = money(portfolio);
  const rows = [...account.ledger].reverse();
  $("ledger-rows").innerHTML = rows.length ? rows.map((trade) => `<tr><td>${safeText(trade.time)}</td><td>${safeText(trade.symbol)}</td><td class="${trade.side === "BUY" ? "positive" : "negative"}">${trade.side}</td><td>${trade.quantity}</td><td>${money(trade.price)}</td><td>${money(trade.fee)}</td></tr>`).join("") : '<tr><td colspan="6" class="muted">No paper trades yet.</td></tr>';
}

function trade(side) {
  const symbol = selectedSymbol();
  const item = quote(symbol);
  const quantity = Number($("trade-quantity").value);
  if (!Number.isInteger(quantity) || quantity <= 0) return showMessage("Enter a positive whole-share quantity.", true);
  if (!item) return showMessage("Instrument unavailable; no trade recorded.", true);
  const gross = item.price * quantity;
  const fee = gross * FEE_RATE;
  if (side === "BUY") {
    if (account.cash < gross + fee) return showMessage("Insufficient demo cash for this simulated buy.", true);
    account.cash -= gross + fee;
    account.holdings[symbol] = (account.holdings[symbol] || 0) + quantity;
  } else {
    if ((account.holdings[symbol] || 0) < quantity) return showMessage("Not enough simulated shares to sell.", true);
    account.cash += gross - fee;
    account.holdings[symbol] -= quantity;
  }
  account.ledger.push({ time: new Date().toLocaleString("en-IN", { timeZone: "Asia/Kolkata" }), symbol, side, quantity, price: item.price, fee });
  saveAccount();
  showMessage(`${side} simulated: ${quantity} ${symbol} at ${money(item.price)}. No broker order was sent.`);
}

async function start() {
  try {
    const response = await fetch("data/demo-market.json", { cache: "no-store" });
    if (!response.ok) throw new Error(`Demo data request failed: HTTP ${response.status}`);
    market = await response.json();
    renderMarket();
    await loadRealSnapshot();
    await loadBacktests();
    $("buy-button").addEventListener("click", () => trade("BUY"));
    $("sell-button").addEventListener("click", () => trade("SELL"));
    $("trade-symbol").addEventListener("change", () => selectInstrument(selectedSymbol()));
    $("reset-button").addEventListener("click", () => {
      if (!window.confirm("Reset this browser's demo cash, holdings, and paper ledger?")) return;
      account = { cash: 100000, holdings: {}, ledger: [] };
      saveAccount();
      showMessage("Local paper account reset. No remote data was changed.");
    });
  } catch (error) {
    console.error("Dashboard failed to load demo data.", error);
    $("demo-status").textContent = "Demo data unavailable";
    $("agent-cards").textContent = "Cannot load the demo snapshot. Check the data file and reload.";
    showMessage("Dashboard could not load its fixture data. No synthetic fallback was substituted.", true);
  }
}

start();
