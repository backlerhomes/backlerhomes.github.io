const viewer = document.querySelector("dialog");
const photos = Array.from(document.querySelectorAll(".gallery a"));
const image = viewer.querySelector("img");
let current = 0;

function showPhoto(index) {
  current = (index + photos.length) % photos.length;
  const link = photos[current];
  image.src = link.href;
  const figure = link.closest("figure");
  image.alt = figure.querySelector(".after img, a img").alt;
  viewer.querySelector("span").textContent =
    `${current + 1} / ${photos.length} · ${figure.querySelector("figcaption").textContent}`;
}

if (viewer.showModal) {
  photos.forEach((link, index) => {
    link.addEventListener("click", event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      showPhoto(index);
      viewer.showModal();
    });
  });
  viewer.querySelectorAll("[data-step]").forEach(button => {
    button.hidden = photos.length < 2;
    button.addEventListener("click", () => showPhoto(current + Number(button.dataset.step)));
  });
  viewer.addEventListener("keydown", event => {
    if (event.key === "ArrowRight") showPhoto(current + 1);
    if (event.key === "ArrowLeft") showPhoto(current - 1);
  });
}
