/* Emplesia theme: small helpers. No libraries, so the site stays light. */
(function () {
	'use strict';

	// Underline the menu item for the current section.
	var path = window.location.pathname.replace(/\/+$/, '') || '/';
	document.querySelectorAll('.site-header .nav a:not(.btn)').forEach(function (a) {
		var href = new URL(a.href, window.location.href).pathname.replace(/\/+$/, '') || '/';
		var isHome = href === '/';
		if ((isHome && path === '/') || (!isHome && (path === href || path.indexOf(href + '/') === 0))) {
			a.classList.add('active');
			a.setAttribute('aria-current', 'page');
		}
	});
	// Close the phone menu after choosing a link.
	document.querySelectorAll('.site-header .nav a').forEach(function (a) {
		a.addEventListener('click', function () {
			var t = document.getElementById('menu');
			if (t) { t.checked = false; }
		});
	});

	// Stories filter: buttons with data-filter="component-slug" show cards with that class (several allowed, space-separated).
	document.querySelectorAll('.filters').forEach(function (bar) {
		var scope = bar.closest('.wrap') || document;
		var buttons = bar.querySelectorAll('button[data-filter]');
		buttons.forEach(function (btn) {
			btn.addEventListener('click', function () {
				var f = btn.getAttribute('data-filter');
				buttons.forEach(function (b) { b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'); });
				scope.querySelectorAll('.wp-block-post-template > li').forEach(function (li) {
					var show = f === 'all' || f.split(' ').some(function (slug) { return li.classList.contains(slug); });
					li.classList.toggle('is-hidden', !show);
				});
			});
		});
	});

	// Light YouTube: load the real player only when someone taps.
	document.addEventListener('click', function (e) {
		var btn = e.target.closest('.video[data-youtube] .play');
		if (!btn) { return; }
		var box = btn.closest('.video');
		var id = box.getAttribute('data-youtube');
		var iframe = document.createElement('iframe');
		iframe.src = 'https://www.youtube-nocookie.com/embed/' + encodeURIComponent(id) + '?autoplay=1&rel=0';
		iframe.title = 'YouTube video';
		iframe.allow = 'accelerometer; autoplay; encrypted-media; gyroscope; picture-in-picture';
		iframe.allowFullscreen = true;
		box.innerHTML = '';
		box.appendChild(iframe);
	});
}());

/* Search: put the cursor in the box when it opens; Esc closes it. */
(function () {
	var t = document.getElementById('search-toggle');
	if (!t) { return; }
	t.addEventListener('change', function () {
		if (t.checked) { var f = document.getElementById('search-d'); if (f) { f.focus(); } }
	});
	document.querySelectorAll('.nav-search-btn').forEach(function (b) {
		b.addEventListener('keydown', function (e) {
			if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); t.checked = !t.checked; t.dispatchEvent(new Event('change')); }
		});
	});
	document.addEventListener('keydown', function (e) {
		if (e.key === 'Escape' && t.checked) { t.checked = false; }
	});
}());

/* Header: slimmer once the page is scrolled. */
(function () {
	var onScroll = function () { document.body.classList.toggle('is-scrolled', window.scrollY > 40); };
	window.addEventListener('scroll', onScroll, { passive: true });
	onScroll();
}());
