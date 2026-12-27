"use strict";

const form = document.querySelector("#subnet-form");
const ip = document.querySelector("#ip");
const mask = document.querySelector("#mask");
const error = document.querySelector("#error");
const copy = document.querySelector("#copy");
const copyStatus = document.querySelector("#copy-status");
let latest = null;
let requestId = 0;
const fields = {
  cidr: "cidr", usable_hosts: "usable_hosts", classification: "classification",
  "ip-result": "ip", "mask-result": "mask", wildcard: "wildcard",
  network: "network", broadcast: "broadcast", first_host: "first_host",
  last_host: "last_host", total_addresses: "total_addresses", note: "note"
};

function renderBits(target, bits, prefix) {
  target.replaceChildren();
  for (let start = 0; start < 32; start += 8) {
    const octet = document.createElement("div");
    octet.className = "octet";
    for (let i = start; i < start + 8; i++) {
      const bit = document.createElement("span");
      bit.className = i < prefix ? "bit" : "bit host";
      bit.textContent = bits[i];
      octet.append(bit);
    }
    target.append(octet);
  }
}

function render(data) {
  latest = data;
  for (const [id, key] of Object.entries(fields)) {
    const value = data[key];
    document.getElementById(id).textContent = typeof value === "number" ? value.toLocaleString("en-US") : value;
  }
  document.querySelector("#bit-count").textContent = data.prefix + " network / " + data.host_bits + " host";
  renderBits(document.querySelector("#ip-bits"), data.ip_binary, data.prefix);
  renderBits(document.querySelector("#mask-bits"), data.mask_binary, data.prefix);
  copy.disabled = false;
}

async function analyze() {
  const id = ++requestId;
  error.hidden = true;
  copyStatus.textContent = "";
  copy.disabled = true;
  try {
    const response = await fetch("/api/analyze", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({ip: ip.value, mask: mask.value})
    });
    const data = await response.json();
    if (id !== requestId) return;
    if (!response.ok) throw new Error(data.error || "Calculation failed.");
    render(data);
  } catch (err) {
    if (id !== requestId) return;
    latest = null;
    for (const field of Object.keys(fields)) document.getElementById(field).textContent = field === "note" ? "" : "—";
    document.querySelector("#bit-count").textContent = "";
    document.querySelector("#ip-bits").replaceChildren();
    document.querySelector("#mask-bits").replaceChildren();
    error.textContent = err.message;
    error.hidden = false;
  }
}

form.addEventListener("submit", event => {
  event.preventDefault();
  analyze();
});
document.querySelectorAll("[data-ip]").forEach(button => button.addEventListener("click", () => {
  ip.value = button.dataset.ip;
  mask.value = button.dataset.mask;
  analyze();
}));
copy.addEventListener("click", async () => {
  if (!latest) return;
  const lines = ["SubnetIQ report", ...Object.entries(latest).filter(([name]) => !name.endsWith("_binary")).map(([name,value]) => name.replaceAll("_", " ") + ": " + value)];
  try {
    await navigator.clipboard.writeText(lines.join("\n"));
    copyStatus.textContent = "Report copied.";
  } catch {
    copyStatus.textContent = "Clipboard unavailable. You can select and copy the displayed results.";
  }
});
analyze();
