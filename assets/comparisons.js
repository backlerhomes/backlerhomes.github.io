document.querySelectorAll(".comparison").forEach(comparison => {
  const slider = comparison.querySelector("input");
  function updateSplit() {
    const before = Number(slider.value);
    comparison.style.setProperty("--split", before + "%");
    slider.setAttribute("aria-valuetext", `${before}% before, ${100 - before}% after`);
  }
  slider.addEventListener("input", updateSplit);
  updateSplit();
  slider.hidden = false;
  comparison.classList.add("interactive");
});

const slides = document.querySelectorAll(".comparison-slide");
if (slides.length > 1) {
  const controls = document.querySelector(".comparison-nav");
  const status = controls.querySelector("span");
  let active = 0;

  function showProject(index) {
    active = (index + slides.length) % slides.length;
    slides.forEach((slide, i) => { slide.hidden = i !== active; });
    const title = slides[active].querySelector("h3").textContent;
    status.textContent = `${active + 1} / ${slides.length}`;
    controls.querySelector("output").textContent = title;
  }

  controls.querySelectorAll("button").forEach(button => {
    button.addEventListener("click", () => showProject(active + Number(button.dataset.step)));
  });
  showProject(0);
  controls.hidden = false;
}
