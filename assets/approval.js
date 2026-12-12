const $ = (id) => document.getElementById(id);
const safeText = (value) => String(value ?? "").replace(/[&<>"']/g, (char) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", "\"": "&quot;", "'": "&#39;" })[char]);

async function loadJson(relative) {
  const response = await fetch(relative, { cache: "no-store" });
  if (!response.ok) throw new Error(`HTTP ${response.status} for ${relative}`);
  return response.json();
}

async function copyText(text) {
  try {
    await navigator.clipboard.writeText(text);
  } catch (error) {
    const textarea = document.createElement("textarea");
    textarea.value = text;
    document.body.appendChild(textarea);
    textarea.select();
    document.execCommand("copy");
    textarea.remove();
  }
}

async function start() {
  try {
    const report = await loadJson("data/weekly-reports/latest.json");
    const backtests = report.backtests || {};
    $("approval-title").textContent = `Review ${report.report_id || "unidentified report"}`;
    $("approval-report-id").textContent = report.report_id || "—";
    $("approval-generated").textContent = report.generated_at_ist || "—";
    $("approval-snapshot-status").textContent = report.real_snapshot?.data_status || "Unavailable";
    $("approval-backtest-status").textContent = backtests.status || "Unavailable";

    const results = backtests.results || [];
    if (backtests.status === "AVAILABLE" && results.length) {
      $("approval-backtest-warning").textContent = `Fixed replay: ${backtests.start_date || "?"} to ${backtests.end_date || "?"}. Not walk-forward approved.`;
      $("approval-backtest-rows").innerHTML = results.map((item) => `<tr><td><strong>${safeText(item.strategy)}</strong></td><td class="${item.net_return_pct >= 0 ? "positive" : "negative"}">${item.net_return_pct >= 0 ? "+" : ""}${item.net_return_pct.toFixed(2)}%</td><td class="negative">${item.max_drawdown_pct.toFixed(2)}%</td><td>${item.trades}</td></tr>`).join("");
    } else {
      $("approval-backtest-warning").textContent = "No completed strategy evidence is available.";
      $("approval-backtest-rows").innerHTML = '<tr><td colspan="4" class="muted">No completed backtest result.</td></tr>';
    }

    $("approve-command").textContent = "/approve";
    $("reject-command").textContent = "/reject";
  } catch (error) {
    console.error("Approval report unavailable.", error);
    $("approval-title").textContent = "Weekly report unavailable";
    $("approval-status-list").textContent = "The latest report could not be loaded. Review GitHub Issue #1 directly.";
  }

  try {
    const latest = await loadJson("data/approvals/latest.json");
    $("approval-status-list").textContent = `Latest decision: ${latest.decision || "none"} · ${latest.created_at_ist || latest.generated_at_ist || "unknown time"}`;
  } catch (error) {
    $("approval-status-list").textContent = "No approval record has been published yet.";
  }

  $("copy-approve").addEventListener("click", async () => {
    await copyText("/approve");
    $("copy-approve").textContent = "Approve command copied";
  });
  $("copy-reject").addEventListener("click", async () => {
    await copyText("/reject");
    $("copy-reject").textContent = "Reject command copied";
  });
}

start();
