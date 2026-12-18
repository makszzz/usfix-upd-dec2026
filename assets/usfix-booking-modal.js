(() => {
  'use strict';
  const selector = 'a[data-usfix-booking]';
  document.addEventListener('click', event => {
    const link = event.target instanceof Element && event.target.closest(selector);
    if (!link || event.defaultPrevented || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    if (!window.HCPWidget || typeof window.HCPWidget.openModal !== 'function') return; // normal link fallback
    try { window.HCPWidget.openModal(); event.preventDefault(); }
    catch (error) { console.warn('Booking popup unavailable; opening booking page.', error); }
  });
  // Contact already loads the separate official lead-form integration.
  if (location.pathname.replace(/\/+$/, '') !== '/contact') {
    const script = document.createElement('script');
    script.async = true;
    script.src = 'https://online-booking.housecallpro.com/script.js?token=a7887f5e7b9549af998fcdce1373dd1c&orgName=USFix-Appliance-Repair';
    document.head.appendChild(script);
  }
})();
