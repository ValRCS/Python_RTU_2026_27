"use strict";
(() => {
  const byId = id => document.getElementById(id);
  const statuses = {
    200: "OK — veiksmīgs pieprasījums; saņemts dokuments.",
    301: "Moved Permanently — resurss pārvietots; Location galvene.",
    403: "Forbidden — piekļuve liegta; pārtrauc pieprasījumus.",
    404: "Not Found — resurss nav atrasts.",
    429: "Too Many Requests — pārtrauc un ievēro servera norādes.",
    500: "Internal Server Error — servera kļūda."
  };
  const status = byId("l8-status");
  function updateStatus() {
    const value = status.value;
    const headers = value === "301" ? "Location: /new-books" : value === "429" ? "Retry-After: 60" : "Content-Type: text/html; charset=utf-8";
    byId("l8-http-message").textContent = "HTTP/1.1 " + value + "\n" + headers + "\n\n" + (value === "200" ? "<h1>Grāmatu katalogs</h1>" : "[cits atbildes saturs vai tukša atbilde]");
    byId("l8-status-out").textContent = value + " " + statuses[value] + "\n" +
      (Number(value) >= 400 ? "raise_for_status() → HTTPError" : "raise_for_status() → nav HTTPError");
  }
  status.addEventListener("change", updateStatus);
  updateStatus();

  const selector = byId("l8-selector");
  const source = byId("l8-selector-source").textContent;
  const parsed = new DOMParser().parseFromString(source, "text/html");
  function updateSelector() {
    const out = byId("l8-selector-out");
    const preview = byId("l8-selector-preview");
    preview.replaceChildren();
    byId("l8-selector-python").textContent = "elements = soup.select(" + JSON.stringify(selector.value) + ")\nprint(len(elements))";
    function draw(node, parent, matches) {
      const row = document.createElement("div");
      row.className = "l8-node" + (matches.includes(node) ? " l8-match" : "");
      const label = document.createElement("span");
      label.textContent = "<" + node.tagName.toLowerCase() + (node.className ? ' class="' + node.className + '"' : "") + ">" + (node.children.length ? "" : " " + node.textContent);
      row.append(label);
      parent.append(row);
      Array.from(node.children).forEach(child => draw(child, row, matches));
    }
    try {
      const matches = [...parsed.body.querySelectorAll(selector.value)];
      Array.from(parsed.body.children).forEach(node => draw(node, preview, matches));
      out.textContent = "Atrasti: " + matches.length + "\n" +
        matches.map(node => node.outerHTML).join("\n");
    } catch {
      Array.from(parsed.body.children).forEach(node => draw(node, preview, []));
      out.textContent = "Nederīgs CSS selektors. Izmēģini .price vai .product h2.";
    }
  }
  byId("l8-selector-run").addEventListener("click", updateSelector);
  selector.addEventListener("keydown", event => {
    if (event.key === "Enter") updateSelector();
  });
  document.querySelectorAll("[data-l8-selector]").forEach(button => button.addEventListener("click", () => { selector.value = button.dataset.l8Selector; updateSelector(); }));
  updateSelector();

  const missing = byId("l8-missing");
  function updatePairing() {
    const names = ["Python pamati", "Datu analīze", "Latvijas vēsture"];
    const prices = missing.checked ? [25.90, 18.00] : [25.90, 32.50, 18.00];
    const scoped = [25.90, missing.checked ? null : 32.50, 18.00];
    const formatPrice = n => n.toFixed(2);
    byId("l8-pairing-out").textContent =
      "Nosaukumi: " + names.join(" | ") + "\nCenas: " + prices.map(formatPrice).join(" | ") +
      "\n\nzip(names, prices):\n" + prices.map((price, i) => names[i] + ": " + formatPrice(price) + (missing.checked && i === 1 ? " ← kļūdaini!" : "")).join("\n") +
      "\n\nKatrs article atsevišķi:\n" + scoped.map((price, i) => names[i] + ": " + (price === null ? "None — izlaists" : formatPrice(price))).join("\n");
  }
  missing.addEventListener("change", updatePairing);
  updatePairing();

  const formats = {
    HTML: source,
    Python: 'products = [\n    {"name": "Python pamati", "price": 25.90},\n    {"name": "Datu analīze", "price": 32.50}\n]',
    JSON: JSON.stringify([{name:"Python pamati",price:25.9},{name:"Datu analīze",price:32.5}], null, 2),
    CSV: "name,price\nPython pamati,25.90\nDatu analīze,32.50"
  };
  const format = byId("l8-format");
  function updateFormat() { byId("l8-format-out").textContent = formats[format.value]; }
  format.addEventListener("change", updateFormat);
  updateFormat();
})();
