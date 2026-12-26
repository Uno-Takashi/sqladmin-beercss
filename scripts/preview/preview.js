// Makes static pages of the admin usable: answers what sqladmin's scripts ask the server.
// Loaded in the head, before the scripts of the page start.
(() => {
  const answers = window.PREVIEW;
  const MISSING = '#static-preview';
  const TEXTS = {
    en: ['Static preview', 'This needs a server. It is not part of the preview.'],
    az: ['Statik önizləmə', 'Bunun üçün server lazımdır. Önizləməyə daxil deyil.'],
    de: ['Statische Vorschau', 'Dafür ist ein Server nötig. Es gehört nicht zur Vorschau.'],
    fr: ['Aperçu statique', 'Ceci nécessite un serveur et ne fait pas partie de l’aperçu.'],
    ja: ['静的プレビュー', 'サーバーが必要なため、このプレビューでは使えません。'],
    ru: ['Статический просмотр', 'Для этого нужен сервер. В просмотр это не входит.'],
    tr: ['Statik önizleme', 'Bunun için bir sunucu gerekir. Önizlemeye dahil değildir.'],
  };
  const [title, missing] = TEXTS[document.documentElement.lang] ?? TEXTS.en;

  let bar;
  let status;
  let timer;
  const explain = () => {
    status.textContent = missing;
    // Shown again, to be above a dialog that was opened later.
    bar.hidePopover();
    bar.showPopover();
    clearTimeout(timer);
    timer = setTimeout(() => (status.textContent = ''), 4000);
  };
  document.addEventListener('DOMContentLoaded', () => {
    bar = document.createElement('aside');
    bar.popover = 'manual';
    bar.className = 'preview-bar';
    bar.ariaLabel = title;
    status = document.createElement('span');
    status.role = 'status';
    bar.append(title, status);
    document.body.append(bar);
    bar.showPopover();
  });

  // What is not there. On the window, so that it comes before the scripts of the page.
  const stop = (event) => {
    event.preventDefault();
    event.stopImmediatePropagation();
    explain();
  };
  // A link, an action, the search or the button that deletes. What opens a dialog still opens it.
  const NEEDS_A_SERVER =
    `a[href="${MISSING}"], [data-url="${MISSING}"]:not([data-bs-toggle]), #modal-delete-button, #search-button`;
  addEventListener('click', (event) => event.target.closest?.(NEEDS_A_SERVER) && stop(event), true);
  addEventListener(
    'submit',
    (event) => {
      const next = event.target.getAttribute('action');
      if (event.target.method === 'post' && next?.endsWith('.html') && event.target.closest('.login')) {
        event.preventDefault();
        location.assign(next);
      } else stop(event);
    },
    true,
  );

  // Relations
  const answer = (address) => {
    const url = new URL(address, location.href);
    const found = answers[`${url.pathname}?name=${url.searchParams.get('name')}`] ?? [];
    const term = (url.searchParams.get('term') ?? '').toLowerCase();
    return { results: found.filter(({ text }) => text.toLowerCase().includes(term)) };
  };
  // Before the handlers that jQuery calls when the page is ready.
  document.addEventListener('DOMContentLoaded', () => {
    window.jQuery?.ajaxTransport('+*', ({ url }) => ({
      send: (headers, done) => done(200, 'success', { text: JSON.stringify(answer(url)) }),
      abort() {},
    }));
  });
})();
