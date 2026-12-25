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

## Web deployment

Run `make site` and `python3 -m http.server 8000 --bind 127.0.0.1 --directory public`
to preview http://127.0.0.1:8000/flint-gfdl/. This build contains the slides
(including speaker notes), background and Reveal.js. It excludes the live terminal.

The GitHub Actions workflow publishes to https://www.marshallward.org/flint-gfdl/
on pushes to `main` or manual runs on `main`. Before the first push:

1. Create the presentation repository on GitHub.
2. Add a dedicated SSH public key to `marshallward/marshallward.github.io`
   under **Settings → Deploy keys**, with write access. This permission covers
   the entire website repository. Protect the presentation's `main` branch.
3. Store its private key as the `PAGES_DEPLOY_KEY` Actions secret in the
   presentation repository. Keep the key out of Git.

The workflow writes to `flint-gfdl/` on the website's `master` branch.
It preserves existing files, so remove obsolete assets separately if needed.
