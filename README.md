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
