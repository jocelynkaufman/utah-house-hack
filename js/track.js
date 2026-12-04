// Utah House Hack — GA4 event tracking.
// Fires one `book_call_click` event whenever a visitor clicks a link whose
// href contains go.stoddgroup.com/widget/bookings/ (the HighLevel booking widget).
// Matches the event name used by stoddgroup.com and utahinvestorhub.com so GA4
// reports stay consistent across the three sites.
(function () {
  if (typeof window === 'undefined') return;

  function getLinkLocation(a) {
    var el = a;
    while (el && el !== document.body) {
      if (el.dataset && el.dataset.linkLocation) return el.dataset.linkLocation;
      if (el.id === 'mobile-menu') return 'mobile_menu';
      if (el.tagName === 'HEADER') return 'header';
      if (el.tagName === 'FOOTER') return 'footer';
      if (el.classList) {
        if (el.classList.contains('hero') || el.classList.contains('pillar-hero')) return 'hero';
        if (el.classList.contains('cta-band') || el.classList.contains('section-dark')) return 'body';
      }
      el = el.parentElement;
    }
    return 'body';
  }

  document.addEventListener('click', function (e) {
    if (typeof window.gtag !== 'function') return;
    var a = e.target.closest && e.target.closest('a');
    if (!a || !a.href) return;
    if (a.href.indexOf('go.stoddgroup.com/widget/bookings/') === -1) return;
    window.gtag('event', 'book_call_click', {
      link_url: a.href,
      link_location: getLinkLocation(a),
      page_path: location.pathname,
      transport_type: 'beacon'
    });
  }, { passive: true });
})();
