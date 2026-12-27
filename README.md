# Flint: Exploring MOM6 from the command line

Edit `slides.txt` (reStructuredText) and run `make` to build `index.html`.
The build uses Pandoc, GNU Make, curl, tar and sha256sum. The first build
downloads Reveal.js 5.2.1; subsequent builds work offline.

Run `make serve` and open http://127.0.0.1:8000/ for the static deck.
Press **S** for speaker notes. To present with a local terminal, see
[LIVE.md](LIVE.md).

The examples use MOM6 revision `a90e165cf` from the
[Flint](https://github.com/marshallward/flint) checkout. The slides
include the command output so the static deck needs neither checkout.

The control-flow and project analysis examples use the development
version of Flint after 0.1.0. In the static deck, press **Down** on
“Which path sets the block size?” for dominators, or on “How Flint
reads one statement” for effects, unused names and module dependencies.

## Web deployment

Run `make site` and `python3 -m http.server 8000 --bind 127.0.0.1 --directory public`
to preview http://127.0.0.1:8000/flint-gfdl/. This build contains the slides
(including speaker notes), background and Reveal.js. It excludes the live terminal.

In this repository's **Settings → Pages → Build and deployment**, set
**Source** to **GitHub Actions**. Publishing directly from the `main` branch
renders the README because `index.html` is generated during the build.

Pushes to `main` and manual workflow runs on `main` publish the contents of
`public/flint-gfdl/` to https://www.marshallward.org/flint-gfdl/. GitHub
Pages supplies the project URL prefix. No separate deploy key is needed.
