# Presenting Flint locally

Run `make live` here and open the private URL printed in the terminal.
Each launch generates a new URL. Use full screen to keep it off the projector.
Stop the server with Ctrl+C in the launching terminal after the talk.

- **Right** skips the demo. **Down** on a Flint command slide opens Bash.
- Type the command yourself. **Up/Down** browse history inside Bash.
  **Ctrl+L** clears the screen. **Esc** or the Return button goes back.
  When another example follows below a terminal, **Alt+Down** continues
  to it. **Alt+Up** returns to the preceding slide.
- **Tab** completes Flint commands, options and paths using the checkout's
  `completions/flint.bash`. Try `flint out` followed by **Tab**.
- One shell persists across demos in a tab. Reload for a fresh session.
  The shell starts in `/MOM6` with `$V` set to the viscosity file,
  `$H` set to the dynamic symmetric memory header directory and
  `legacy.f` available directly. The `reference/` directory is disposable.
- The standalone API programs are outside the demo shell.

## Setup

For a Linux installation with the same
`/usr` layout, install Bubblewrap, Bash, util-linux, Python 3.11+ and
Pandoc. Run `make live-setup` once to install aiohttp and download
xterm.js 5.5.0. Set `FLINT_ROOT` if the checkout containing
`build/flint` and `samples/mom6` is outside `~/python/flint`.

## Public copies

Publish the static `index.html`, `img/` and `reveal.js/` only.
The live server adds the terminal in memory. `make serve` stays static.
Never publish a saved copy of the live page, share the private link,
forward port 8765 or proxy this service. It runs a real shell.

The server listens on IPv4 loopback, checks the host and WebSocket origin,
and requires the random launch path. Bubblewrap isolates the shell from
the network and home directory. The demo files, system tools and libraries
are mounted read-only. This is for a trusted presenter on a personal machine;
it does not set CPU or memory quotas or provide public multi-user isolation.
