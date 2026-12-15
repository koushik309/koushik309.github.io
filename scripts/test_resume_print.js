const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
const path = require("node:path");
const script = fs.readFileSync(path.join(__dirname, "../site/assets/resume.js"), "utf8");

function simulate(url, readyState) {
  let prints = 0;
  let click, loaded, replacedUrl;
  const location = new URL(url);
  const window = {
    print: () => ++prints,
    addEventListener: (event, callback, options) => {
      assert.equal(event, "load"); assert.equal(options.once, true); loaded = callback;
    }
  };
  const button = {addEventListener(event, callback) {assert.equal(event, "click"); click = callback;}};
  const document = {readyState, querySelector: (selector) => selector === "#print-resume" ? button : null};
  vm.runInNewContext(script, {
    window, document, location, URL, URLSearchParams,
    history: {replaceState: (_, __, url) => {replacedUrl=url;}},
    requestAnimationFrame: callback => callback()
  });
  return {count: () => prints, click: () => click(), loaded: () => loaded?.(), url: () => replacedUrl};
}
for (const prefix of ["", "de/"]) {
  const url = "https://example.com/" + prefix + "resume.html";
  const auto = simulate(url + "?print=1", "loading");
  assert.equal(auto.count(), 0);
  auto.loaded(); assert.equal(auto.count(), 1); assert.equal(auto.url(), url);
  auto.click(); assert.equal(auto.count(), 2);
  const versioned = simulate(url + "?print=1&v=0123456789abcdef", "loading");
  versioned.loaded(); assert.equal(versioned.count(), 1);
  assert.equal(versioned.url(), url + "?v=0123456789abcdef");
  const alreadyLoaded = simulate(url + "?print=1", "complete");
  assert.equal(alreadyLoaded.count(), 1);
  const preview = simulate(url, "complete");
  assert.equal(preview.count(), 0);
  preview.click(); assert.equal(preview.count(), 1);
}
console.log("Verified manual and language-specific automatic print behavior.");
