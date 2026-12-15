(() => {
  const print = () => window.print();
  document.querySelector('#print-resume')?.addEventListener('click', print);
  // The portfolio's Print résumé link requests printing only once, after the
  // language-specific résumé and its optional photograph have finished loading.
  if (new URLSearchParams(location.search).get('print') === '1') {
    const autoPrint = () => {
      try {
        const url = new URL(location.href);
        url.searchParams.delete('print');
        history.replaceState(null, '', url.href);
      } catch (_) {}
      requestAnimationFrame(print);
    };
    if (document.readyState === 'complete') autoPrint();
    else window.addEventListener('load', autoPrint, {once:true});
  }
})();
