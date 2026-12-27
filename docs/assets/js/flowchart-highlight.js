function highlightFlowcharts() {
  const blocks = document.querySelectorAll("article .highlight pre code, article pre code");
  blocks.forEach((code) => {
    const raw = code.textContent || "";
    if (!/([↓→↔←┌┐└┘│─]|->|<-)/.test(raw)) return;
    if (code.dataset.flowColored === "1") return;
    code.dataset.flowColored = "1";
    code.classList.add("nohighlight");

    const lines = raw.split("\n");
    code.innerHTML = lines
      .map((line) => {
        let html = line
          .replace(/&/g, "&amp;")
          .replace(/</g, "&lt;")
          .replace(/>/g, "&gt;");
        // Color Unicode & ASCII flow arrows green
        html = html.replace(/(&lt;-&gt;|-&gt;|&lt;-|[↓→↔←]+)/g, '<span class="flow-arrow">$1</span>');
        // Color bracketed stages [Like This] orange
        html = html.replace(/(\[[^\]]+\])/g, '<span class="flow-node">$1</span>');
        // Color parenthetical notes (like this) cyan
        html = html.replace(/(\([^)]+\))/g, '<span class="flow-note">$1</span>');
        // Color key architectural component names purple
        html = html.replace(
          /\b(User(?:\s+Authentication)?|Caller|Frontend(?:\s+UI)?|Backend(?:\s+API)?|Web App|Admin Dashboard|AI (?:Service|Backend|Model|Voice Agent)|Real-Time Voice Room|Post-Call Pipeline|Job Scraper|Telephony(?: Gateway)?|Database|Vector Store|Cloud Storage|Monitoring Dashboard|Log Pipeline|LLM|API Request|API Response)\b/g,
          '<span class="flow-head">$1</span>'
        );
        return html;
      })
      .join("\n");
  });
}

if (document.readyState === "complete") {
  highlightFlowcharts();
} else {
  window.addEventListener("load", highlightFlowcharts);
}
