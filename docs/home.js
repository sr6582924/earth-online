const lang = document.getElementById("lang");
function translate(english) {
  document.documentElement.lang = english ? "en" : "zh-CN";
  document.title =
    "Earth Online · " +
    (english ? "The Open Digital Mirror of Earth" : "开放的数字地球镜像");
  lang.textContent = english ? "中文" : "EN";
  document.querySelectorAll("[data-en]").forEach((el) => {
    el.dataset.zh ??= el.textContent;
    el.textContent = english ? el.dataset.en : el.dataset.zh;
  });
  document.querySelectorAll("[data-doc]").forEach((el) => {
    el.href =
      "https://github.com/sr6582924/earth-online/blob/main/" +
      el.dataset.doc +
      (english ? ".md" : ".zh-CN.md");
  });
  document
    .getElementById("globe")
    .setAttribute(
      "aria-label",
      english
        ? "Illustrative globe. Drag or use arrow keys to rotate."
        : "地球示意图，可拖动或用方向键旋转",
    );
}
lang.onclick = () => translate(document.documentElement.lang !== "en");
const language = new URLSearchParams(location.search).get("lang");
translate(
  language
    ? language === "en"
    : !navigator.language.toLowerCase().startsWith("zh"),
);
