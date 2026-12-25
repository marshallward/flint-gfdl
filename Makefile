index.html: slides.txt Makefile gfdl.revealjs scripts/reveal_attributes.lua reveal.js/css/theme/gfdl.css
	pandoc -s -f rst -t revealjs --slide-level=2 \
	  -V revealjs-url=./reveal.js -V theme=gfdl -V slideNumber=true \
	  -V width=1280 -V height=720 -V transition=slide \
	  --template=gfdl.revealjs --syntax-highlighting=none \
	  --lua-filter=scripts/reveal_attributes.lua $< -o $@

reveal.js/dist/reveal.js:
	@set -eu; archive=$$(mktemp); trap 'rm -f "$$archive"' EXIT; \
	curl -fsSL https://registry.npmjs.org/reveal.js/-/reveal.js-5.2.1.tgz -o "$$archive"; \
	echo "359b575dd51bbda32f89b2fd4c7dc46ad7389a805572158916c29252f7a27333  $$archive" | sha256sum -c -; \
	mkdir -p reveal.js; \
	tar -xzf "$$archive" -C reveal.js --strip-components=1 package/dist package/plugin package/LICENSE

live/xterm/xterm.js:
	@set -eu; archive=$$(mktemp); trap 'rm -f "$$archive"' EXIT; \
	curl -fsSL https://registry.npmjs.org/@xterm/xterm/-/xterm-5.5.0.tgz -o "$$archive"; \
	echo "bd954fa721872170188cc5d7e83e88db3c83c9a18a4e8d24c2783d26491f59d2  $$archive" | sha256sum -c -; \
	mkdir -p live/xterm; \
	tar -xzf "$$archive" -C live/xterm --strip-components=2 package/lib/xterm.js package/css/xterm.css; \
	tar -xzf "$$archive" -C live/xterm --strip-components=1 package/LICENSE

reveal.js/css/theme/gfdl.css: gfdl.css | reveal.js/dist/reveal.js
	mkdir -p $(@D)
	cp $< $@

.PHONY: serve
serve: index.html
	python3 -m http.server 8000 --bind 127.0.0.1

# Publish only the static presentation. Keep the local shell out of the site.
.PHONY: site
site: index.html img/bg_gfdl.jpg
	mkdir -p public/flint-gfdl/img public/flint-gfdl/reveal.js/css/theme
	cp index.html public/flint-gfdl/
	cp img/bg_gfdl.jpg public/flint-gfdl/img/
	cp -R reveal.js/dist reveal.js/plugin reveal.js/LICENSE public/flint-gfdl/reveal.js/
	cp reveal.js/css/theme/gfdl.css public/flint-gfdl/reveal.js/css/theme/

LIVE_ENV ?= $(HOME)/.cache/flint-gfdl/live-env
FLINT_ROOT ?= $(HOME)/python/flint
.PHONY: live live-setup
live-setup: live/xterm/xterm.js
	python3 -m venv "$(LIVE_ENV)"
	"$(LIVE_ENV)/bin/python" -m pip install aiohttp==3.14.5

live: index.html live/xterm/xterm.js
	"$(LIVE_ENV)/bin/python" live/server.py "$(FLINT_ROOT)"
