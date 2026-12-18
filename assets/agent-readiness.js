(() => {
  'use strict';
  const schema = {type: 'object', properties: {highEnd: {type: 'boolean', description: 'True for high-end appliances such as Sub-Zero.'}}, additionalProperties: false};
  if (navigator.modelContext && typeof navigator.modelContext.registerTool === 'function') {
    try {
      navigator.modelContext.registerTool({
        name: 'appliance_diagnostic_fee',
        description: 'Look up USFix Appliance Repair’s published diagnostic fee in USD. This does not book service or provide a final repair quote.',
        inputSchema: schema,
        execute: async (input = {}) => {
          if (input.highEnd !== undefined && typeof input.highEnd !== 'boolean') throw new TypeError('highEnd must be boolean');
          return {content: [{type: 'text', text: JSON.stringify({price: input.highEnd ? 120 : 99, priceCurrency: 'USD', note: 'Diagnostic fee applied toward an approved repair. Final repair price depends on diagnosis, parts and labor.', quoteUrl: new URL('/get-a-quote', location.origin).href, telephone: '+13608360409'})}]};
        }
      });
    } catch (error) { console.warn('USFix browser tool could not be registered', error); }
  }
  function updateLinks() {
    const root = document.getElementById('root');
    if (!root) return;
    // React replaces the server-rendered children on its first commit.
    if (root.hasAttribute('data-server-rendered') && !root.querySelector('nav[aria-label="Company information"]')) root.removeAttribute('data-server-rendered');
    root.querySelectorAll('a[href="#"]').forEach(a => {
      if (a.textContent.includes('Privacy Policy')) a.href = '/privacy';
      if (a.textContent.includes('Terms & Conditions')) a.href = '/terms';
    });
    const footer = root.querySelector('footer');
    if (footer && !footer.querySelector('[data-agent-links]')) {
      const nav = document.createElement('nav');
      nav.dataset.agentLinks = 'true'; nav.setAttribute('aria-label', 'Company information');
      nav.className = 'container py-5 flex flex-wrap gap-4 text-sm text-gray-300';
      [['Contact', '/contact'], ['Pricing', '/pricing']].forEach(([label, href]) => { const a = document.createElement('a'); a.href = href; a.textContent = label; nav.appendChild(a); });
      footer.appendChild(nav);
    }
    const canonical = document.querySelector('link[rel="canonical"]');
    if (canonical) canonical.href = location.origin + location.pathname;
    const og = document.querySelector('meta[property="og:url"]');
    if (og) og.content = location.origin + location.pathname;
    root.querySelectorAll('a[href="/contact"], a[href="/pricing"], a[href="/terms"], a[href="/privacy"]').forEach(a => {
      if (a.dataset.serverPage) return;
      a.dataset.serverPage = 'true';
      a.addEventListener('click', e => { if (!e.ctrlKey && !e.metaKey && !e.shiftKey && !e.altKey && e.button === 0) { e.preventDefault(); e.stopPropagation(); location.assign(a.href); } }, true);
    });
  }
  const root = document.getElementById('root');
  if (root) new MutationObserver(updateLinks).observe(root, {childList: true, subtree: true});
  updateLinks();
})();
