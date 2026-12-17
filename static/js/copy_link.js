function copyShortUrl(btn) {
    const url = btn.dataset.url;
    navigator.clipboard.writeText(url).then(() => {
      const originalText = btn.textContent;
      btn.textContent = "Copied!";
      btn.classList.add("bg-orange");
      setTimeout(() => {
        btn.textContent = originalText;
        btn.classList.remove("bg-orange");
      }, 1500);
    });
  }