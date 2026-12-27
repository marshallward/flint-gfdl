"""Local, opt-in presentation mode. Never deploy or proxy this server."""
import asyncio
import contextlib
import os
from pathlib import Path
import secrets
import shutil
import sys
import termios

from aiohttp import web

DECK = Path(__file__).resolve().parents[1]
ROOT = Path(sys.argv[1]).resolve()
MOM = ROOT / "samples/mom6"
ORIGIN = "http://127.0.0.1:8765"
PREFIX = "/" + secrets.token_urlsafe(32) + "/"


def sandbox():
    # Disposable filesystem, private PID and network namespaces. Never fall
    # back to the presenter's login shell if user namespaces are unavailable.
    return [
        "bwrap", "--unshare-all", "--die-with-parent", "--clearenv",
        "--ro-bind", "/usr/bin", "/usr/bin", "--ro-bind", "/usr/lib", "/usr/lib",
        "--ro-bind", "/usr/share/terminfo", "/usr/share/terminfo",
        "--symlink", "usr/bin", "/bin", "--symlink", "usr/lib", "/lib",
        "--symlink", "usr/lib", "/lib64", "--proc", "/proc", "--dev", "/dev",
        "--tmpfs", "/tmp", "--dir", "/home/demo",
        "--ro-bind", str(ROOT / "build/flint"), "/tools/flint",
        "--ro-bind", str(ROOT / "completions/flint.bash"), "/tools/flint.bash",
        "--ro-bind", str(MOM / "src"), "/MOM6/src",
        "--ro-bind", str(MOM / "config_src/memory"), "/MOM6/config_src/memory",
        "--ro-bind", str(DECK / "legacy.f"), "/MOM6/legacy.f",
        "--chdir", "/MOM6", "--setenv", "HOME", "/home/demo",
        "--setenv", "PATH", "/tools:/usr/bin", "--setenv", "TERM", "xterm-256color",
        "--setenv", "LANG", "C.UTF-8", "--setenv", "OMP_NUM_THREADS", "4",
        "--setenv", "V", "src/parameterizations/lateral/MOM_hor_visc.F90",
        "--setenv", "H", "config_src/memory/dynamic_symmetric",
        "--setenv", "PS1", r"\[\e[1;36m\]MOM6\[\e[0m\] $ ",
        "/usr/bin/setsid", "-c", "/bin/bash", "--noprofile", "--rcfile", "/tools/flint.bash", "-i",
    ]


async def terminal(request):
    if request.headers.get("Origin") != ORIGIN:
        raise web.HTTPForbidden()
    ws = web.WebSocketResponse(max_msg_size=65536, heartbeat=30)
    await ws.prepare(request)
    master, slave = os.openpty()
    try:
        termios.tcsetwinsize(slave, (21, 87))
        proc = await asyncio.create_subprocess_exec(
            *sandbox(), stdin=slave, stdout=slave, stderr=slave, env={"PATH": "/usr/bin"})
    except BaseException:
        os.close(master)
        raise
    finally:
        os.close(slave)
    loop = asyncio.get_running_loop()
    os.set_blocking(master, False)

    async def output():
        ready = asyncio.Event()
        try:
            while True:
                ready.clear()
                loop.add_reader(master, ready.set)
                await ready.wait()
                loop.remove_reader(master)
                data = os.read(master, 16384)
                if not data:
                    break
                await ws.send_bytes(data)
        except OSError:
            pass  # Linux returns EIO when the shell exits.
        finally:
            loop.remove_reader(master)
            await ws.close()

    pump = asyncio.create_task(output())
    try:
        async for msg in ws:
            if msg.type == web.WSMsgType.TEXT:
                data = msg.data.encode()
                while data:
                    try:
                        data = data[os.write(master, data):]
                    except BlockingIOError:
                        await asyncio.sleep(.01)
    finally:
        pump.cancel()
        with contextlib.suppress(asyncio.CancelledError):
            await pump
        os.close(master)
        with contextlib.suppress(ProcessLookupError):
            proc.kill()
        await proc.wait()
    return ws


async def page(request):
    html = (DECK / "index.html").read_text()
    assets = """
    <link rel="stylesheet" href="live/xterm/xterm.css">
    <link rel="stylesheet" href="live/terminal.css">
    <script src="live/xterm/xterm.js"></script>
    <script src="live/terminal.js"></script>
    """
    html = html.replace('<script src="./reveal.js/dist/reveal.js">',
                        assets + '<script src="./reveal.js/dist/reveal.js">', 1)
    return web.Response(text=html, content_type="text/html", headers={
        "Cache-Control": "no-store", "Referrer-Policy": "no-referrer",
        "Content-Security-Policy": "frame-ancestors 'self'; connect-src 'self' ws://127.0.0.1:8765",
    })


@web.middleware
async def local(request, handler):
    if request.host != "127.0.0.1:8765" or request.remote != "127.0.0.1":
        raise web.HTTPForbidden()
    return await handler(request)


if __name__ == "__main__":
    if not shutil.which("bwrap") or not (ROOT / "build/flint").is_file():
        sys.exit("Need bubblewrap and a built FLINT_ROOT/build/flint.")
    app = web.Application(middlewares=[local])
    app.router.add_get(PREFIX + "index.html", page)
    app.router.add_get(PREFIX + "terminal", terminal)
    for folder in ("reveal.js", "img", "live"):
        app.router.add_static(PREFIX + folder, DECK / folder)
    web.run_app(app, host="127.0.0.1", port=8765, access_log=None, shutdown_timeout=1,
                print=lambda _: print("Private demo URL:", ORIGIN + PREFIX + "index.html", flush=True))
