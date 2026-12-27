// Only the loopback server includes this file. Leave the static deck intact.
(() => {
  if (location.origin !== 'http://127.0.0.1:8765' ||
      new URLSearchParams(location.search).has('print-pdf')) return;

  const deck = document.querySelector('.reveal');
  for (const slide of deck.querySelectorAll('.slides section')) {
    if (!slide.querySelector(':scope > pre.command')) continue;
    const demo = document.createElement('section');
    demo.className = 'live-demo';
    demo.id = slide.id + '-live';
    demo.innerHTML = `<div class="live-label"><strong>Live · MOM6</strong>
      <span></span><button type="button">Esc ↑ Return</button></div>
      <div class="live-screen"></div>`;
    demo.querySelector('span').textContent = slide.querySelector('h1,h2').textContent;
    demo.querySelector('button').onclick = () => Reveal.up();
    if (slide.parentElement.classList.contains('slides')) {
      const stack = document.createElement('section');
      slide.replaceWith(stack);
      stack.append(slide, demo);
    } else {
      slide.after(demo);
    }
  }

  const host = document.createElement('div');
  let term, socket;
  function connect() {
    term = new Terminal({
      cols: 87, rows: 21, fontSize: 20, fontFamily: 'monospace', lineHeight: 1,
      cursorBlink: true, scrollback: 5000, theme: {
        background: '#081222', foreground: '#ffffff', brightCyan: '#8dcffc'
      }
    });
    term.open(host);
    const url = new URL('terminal', location.href);
    url.protocol = 'ws:';
    socket = new WebSocket(url);
    socket.binaryType = 'arraybuffer';
    socket.onmessage = e => term.write(new Uint8Array(e.data));
    socket.onclose = () => term.writeln('\r\n[Disconnected. Reload the page to reconnect.]');
    term.onData(data => {
      if (socket.readyState === WebSocket.OPEN) socket.send(data);
    });
    term.attachCustomKeyEventHandler(event => event.key !== 'Escape' &&
      !(event.altKey && ['ArrowDown', 'ArrowUp'].includes(event.key)));
  }
  host.addEventListener('keydown', event => {
    event.stopPropagation();
    if (event.altKey && ['ArrowDown', 'ArrowUp'].includes(event.key)) {
      event.preventDefault();
      if (event.key === 'ArrowDown') Reveal.down();
      else Reveal.up();
    } else if (event.key === 'Escape') {
      event.preventDefault();
      Reveal.up();
    }
  });
  host.addEventListener('keyup', e => e.stopPropagation());
  host.addEventListener('keypress', e => e.stopPropagation());
  host.addEventListener('wheel', e => e.stopPropagation());

  function show() {
    const screen = Reveal.getCurrentSlide()?.querySelector('.live-screen');
    if (!screen || Reveal.isOverview() || window !== window.top) {
      term?.blur();
      return;
    }
    screen.append(host);
    if (!term) connect();
    term.focus();
  }
  for (const event of ['ready', 'slidechanged', 'overviewhidden']) {
    deck.addEventListener(event, show);
  }
})();
