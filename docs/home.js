// Keep previously shared language URLs working / 兼容旧版语言参数。
const requested = new URLSearchParams(location.search).get("lang");
const languageLink = document.getElementById("lang");
if (location.protocol === "file:" && document.documentElement.lang === "en") {
  languageLink.href = "index.html";
}
if (location.hash) languageLink.hash = location.hash;
if (requested === "en" || requested === "zh-CN") {
  const page = requested === "en" ? "en.html" : location.protocol === "file:" ? "index.html" : "./";
  location.replace(page + location.hash);
}
