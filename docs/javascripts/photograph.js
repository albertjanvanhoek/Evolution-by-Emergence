// The same conditional probabilities as one_photograph in research/power-and-correction/check.py.
document$.subscribe(() => {
  const box = document.querySelector("[data-photo]");
  if (!box || box.dataset.ready) return;
  box.dataset.ready = "true";
  const readers = box.querySelector("#reader-count");
  const price = box.querySelector("#price");
  const reset = box.querySelector("button");
  const uncertainty = p => p * (1 - p);
  function update() {
    const n = readers.valueAsNumber;
    const cost = price.valueAsNumber;
    box.querySelector("#reader-value").value = n;
    box.querySelector("#price-value").value = cost;
    const independent = 7 ** n / (7 ** n + 3 ** n);
    const shared = (9 * 3 ** n + 1) / (10 * (3 ** n + 1));
    [independent, shared].forEach((p, index) => {
      const positive = 0.6 * p + 0.4 * (1 - p);
      const afterYes = 0.6 * p / positive;
      const afterNo = 0.4 * p / (1 - positive);
      const gain = 10000 * (uncertainty(p)
        - positive * uncertainty(afterYes) - (1 - positive) * uncertainty(afterNo));
      const panel = box.querySelectorAll("section")[index];
      panel.querySelector("[data-confidence]").textContent = (100 * p).toFixed(1) + "%";
      panel.querySelector("[data-gain]").textContent = (gain < 0.005 ? "< 0.01" : gain.toFixed(2)) + " points";
      panel.querySelector("[data-choice]").textContent = gain > cost ? "Buy" : "Decline";
    });
  }
  reset.onclick = () => {
    readers.value = 6;
    price.value = 10;
    update();
  };
  readers.oninput = price.oninput = update;
  update();
  box.querySelector(".ebe-controls").hidden = false;
  reset.hidden = false;
});
