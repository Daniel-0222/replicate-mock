/**
 * Replicate Mock - Main JavaScript
 * Handles tabs, search, and interactive features
 */

document.addEventListener('DOMContentLoaded', function () {

    // ── Global Search ────────────────────────────────────────
    const globalSearch = document.getElementById('global-search');
    if (globalSearch) {
        // Ctrl+K shortcut
        document.addEventListener('keydown', function (e) {
            if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
                e.preventDefault();
                globalSearch.focus();
            }
        });

        // Navigate on Enter
        globalSearch.addEventListener('keydown', function (e) {
            if (e.key === 'Enter') {
                e.preventDefault();
                const query = this.value.trim();
                if (query) {
                    window.location.href = '/search?q=' + encodeURIComponent(query);
                }
            }
        });
    }

    // ── Code Sample Tabs (Homepage) ──────────────────────────
    const codeTabs = document.querySelectorAll('.code-tab');
    codeTabs.forEach(function (tab) {
        tab.addEventListener('click', function () {
            const lang = this.getAttribute('data-lang');
            const parent = this.closest('.code-sample') || this.closest('.code-content')?.parentElement;
            if (!parent) return;

            // Deactivate all tabs in this group
            parent.querySelectorAll('.code-tab').forEach(function (t) {
                t.classList.remove('active');
            });
            this.classList.add('active');

            // Show correct code block
            parent.querySelectorAll('.code-block').forEach(function (block) {
                if (block.getAttribute('data-lang') === lang) {
                    block.classList.remove('hidden');
                } else if (block.hasAttribute('data-lang')) {
                    block.classList.add('hidden');
                }
            });
        });
    });

    // ── Playground Tabs ──────────────────────────────────────
    const playgroundTabs = document.querySelectorAll('.playground-tab');
    playgroundTabs.forEach(function (tab) {
        tab.addEventListener('click', function () {
            const target = this.getAttribute('data-target');
            const container = this.closest('.playground-input') || this.closest('.playground-output');
            if (!container) return;

            // Deactivate tabs in this container header
            const header = this.closest('.playground-tabs');
            if (header) {
                header.querySelectorAll('.playground-tab').forEach(function (t) {
                    t.classList.remove('active');
                });
            }
            this.classList.add('active');

            // Show/hide panels
            container.querySelectorAll('.playground-panel').forEach(function (panel) {
                if (panel.id === target) {
                    panel.classList.add('active');
                } else {
                    panel.classList.remove('active');
                }
            });
        });
    });

    // ── Copy Button ──────────────────────────────────────────
    const copyButtons = document.querySelectorAll('.copy-btn');
    copyButtons.forEach(function (btn) {
        btn.addEventListener('click', function (e) {
            e.preventDefault();
            const text = this.getAttribute('data-copy');
            if (text && navigator.clipboard) {
                navigator.clipboard.writeText(text).then(function () {
                    btn.innerHTML = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="20 6 9 17 4 12"/></svg>';
                    setTimeout(function () {
                        btn.innerHTML = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></svg>';
                    }, 2000);
                });
            }
        });
    });

    // ── API TOC Active State ─────────────────────────────────
    const tocLinks = document.querySelectorAll('.api-toc a');
    if (tocLinks.length > 0) {
        const observer = new IntersectionObserver(function (entries) {
            entries.forEach(function (entry) {
                if (entry.isIntersecting) {
                    const id = entry.target.getAttribute('id');
                    tocLinks.forEach(function (link) {
                        link.classList.remove('active');
                        if (link.getAttribute('href') === '#' + id) {
                            link.classList.add('active');
                        }
                    });
                }
            });
        }, { rootMargin: '-100px 0px -60% 0px' });

        document.querySelectorAll('.api-section[id]').forEach(function (section) {
            observer.observe(section);
        });
    }

    // ── Theme Toggle ─────────────────────────────────────────
    const themeButtons = document.querySelectorAll('.theme-btn');
    themeButtons.forEach(function (btn) {
        btn.addEventListener('click', function () {
            themeButtons.forEach(function (b) { b.classList.remove('active'); });
            this.classList.add('active');
        });
    });

});
