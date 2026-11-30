// Render KaTeX after the first load and after every instant-navigation swap.
// The knowledge base uses `$...$` / `$$...$$`, which pymdownx.arithmatex
// converts to \(...\) / \[...\]; KaTeX auto-render finishes the job.

(function () {
  "use strict";

  function render(root) {
    if (!window.renderMathInElement) {
      return;
    }
    window.renderMathInElement(root || document.body, {
      delimiters: [
        { left: "\\[", right: "\\]", display: true },
        { left: "\\(", right: "\\)", display: false }
      ],
      throwOnError: false,
      ignoredTags: ["script", "noscript", "style", "textarea", "pre", "code"]
    });
  }

  function boot() {
    render(document.body);
  }

  if (typeof document$ !== "undefined" && typeof document$.subscribe === "function") {
    document$.subscribe(boot);
  } else if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot);
  } else {
    boot();
  }
})();
