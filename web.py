from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import io
from pathlib import Path
import sys
from urllib.parse import parse_qs, unquote, urlparse
import webbrowser


SHORT_ROUTES = {
    "/": "herramientas/login.html",
    "/login": "herramientas/login.html",
    "/portal": "herramientas/portal.html",
    "/infosol": "herramientas/Infosol.html",
    "/ventas": "herramientas/ventas.html",
    "/munich": "herramientas/munich.html",
    "/vensol": "herramientas/vensol.html",
    "/ropa": "webs/web-ropa.html",
    "/servicios": "webs/web-servicios-publicidad.html",
    "/tarjetas": "webs/tarjetas.html",
    "/linkedins": "webs/linkeinds.html",
    "/brandbook": "webs/Brand Book + Design System.html",
    "/design-system": "webs/Brand Book + Design System.html",
}

FAVICON_SVG_DATA_URI = (
    "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='12 65 182 70'%3E"
    "%3Cpath d='M57 71h18l10 37 22-31V71l19 1 9 36 23-37h18l7 29-20-3-19 34h-21l2-8-5-2-7-25-20 35H74L62 96l-19 35H22l-7-29h17l4 6z' fill='%23ffffff'/%3E"
    "%3C/svg%3E"
)

FAVICON_HEAD_TAG = (
    f'<link id="mz-dynamic-favicon" rel="icon" type="image/svg+xml" href="{FAVICON_SVG_DATA_URI}">'
)

SUITE_ENHANCEMENT_SNIPPET = """
<style id="mz-suite-enhancement-css">
  @media (pointer: fine) {
    html.mz-custom-cursor-active,
    html.mz-custom-cursor-active *,
    body.mz-custom-cursor-active,
    body.mz-custom-cursor-active * {
      cursor: none !important;
    }

    html.mz-custom-cursor-active input,
    html.mz-custom-cursor-active textarea,
    html.mz-custom-cursor-active select,
    html.mz-custom-cursor-active [contenteditable="true"],
    body.mz-custom-cursor-active input,
    body.mz-custom-cursor-active textarea,
    body.mz-custom-cursor-active select,
    body.mz-custom-cursor-active [contenteditable="true"] {
      cursor: text !important;
    }
  }

  #mz-cursor-dot,
  #mz-cursor-ring {
    position: fixed;
    top: 0;
    left: 0;
    pointer-events: none;
    z-index: 2147483647;
    border-radius: 999px;
    transform: translate(-50%, -50%);
    opacity: 0;
    transition: opacity 0.08s ease, width 0.12s ease, height 0.12s ease, border-color 0.12s ease, background 0.12s ease;
  }

  #mz-cursor-dot {
    width: 6px;
    height: 6px;
    background: #ffffff;
    box-shadow: 0 0 8px rgba(255, 255, 255, 0.55);
  }

  #mz-cursor-ring {
    width: 28px;
    height: 28px;
    border: 1.5px solid rgba(255, 255, 255, 0.88);
    background: transparent;
  }

  body.mz-cursor-hover #mz-cursor-ring {
    width: 38px;
    height: 38px;
    border-color: #ffffff;
    background: rgba(255, 255, 255, 0.08);
  }

  body.mz-cursor-text #mz-cursor-dot,
  body.mz-cursor-text #mz-cursor-ring {
    opacity: 0 !important;
  }

  #mz-page-transition {
    position: fixed;
    inset: 0;
    z-index: 99990;
    pointer-events: none;
    background: #070709;
    opacity: 1;
    transition: opacity 0.24s cubic-bezier(0.22, 1, 0.36, 1);
  }

  #mz-page-transition.is-ready {
    opacity: 0;
  }

  #mz-page-transition.is-leaving {
    opacity: 1;
    pointer-events: auto;
  }
</style>
<div id="mz-page-transition" aria-hidden="true"></div>
<div id="mz-cursor-ring" aria-hidden="true"></div>
<div id="mz-cursor-dot" aria-hidden="true"></div>
<script id="mz-suite-enhancement-js">
(function () {
  if (window.__mzSuiteEnhanced) return;
  window.__mzSuiteEnhanced = true;

  function ensureFavicon() {
    const uri = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='12 65 182 70'%3E%3Cpath d='M57 71h18l10 37 22-31V71l19 1 9 36 23-37h18l7 29-20-3-19 34h-21l2-8-5-2-7-25-20 35H74L62 96l-19 35H22l-7-29h17l4 6z' fill='%23ffffff'/%3E%3C/svg%3E";
    let link = document.querySelector("link[rel~='icon']");
    if (!link) {
      link = document.createElement("link");
      link.rel = "icon";
      document.head.appendChild(link);
    }
    link.type = "image/svg+xml";
    link.href = uri;
  }
  ensureFavicon();

  const hasFinePointer = Boolean(window.matchMedia && window.matchMedia("(pointer: fine)").matches);
  if (hasFinePointer) {
    document.documentElement.classList.add("mz-custom-cursor-active");
    if (document.body) document.body.classList.add("mz-custom-cursor-active");
  }

  const overlay = document.getElementById("mz-page-transition");
  const dot = document.getElementById("mz-cursor-dot");
  const ring = document.getElementById("mz-cursor-ring");

  function revealPage() {
    requestAnimationFrame(() => {
      if (overlay) overlay.classList.add("is-ready");
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", () => {
      ensureFavicon();
      if (hasFinePointer && document.body) {
        document.body.classList.add("mz-custom-cursor-active");
      }
      revealPage();
    }, { once: true });
  } else {
    revealPage();
  }

  window.addEventListener("pageshow", () => {
    ensureFavicon();
    if (hasFinePointer) {
      document.documentElement.classList.add("mz-custom-cursor-active");
      if (document.body) document.body.classList.add("mz-custom-cursor-active");
    }
    if (overlay) {
      overlay.classList.remove("is-leaving");
      overlay.classList.add("is-ready");
    }
  });

  document.addEventListener("click", (e) => {
    if (e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    const anchor = e.target.closest("a[href]");
    if (!anchor) return;
    const href = anchor.getAttribute("href");
    if (!href || href.startsWith("#") || href.startsWith("javascript:") || anchor.target === "_blank") return;

    const url = new URL(href, window.location.href);
    if (url.origin !== window.location.origin) return;

    e.preventDefault();
    if (overlay) {
      overlay.classList.remove("is-ready");
      overlay.classList.add("is-leaving");
    }
    setTimeout(() => {
      window.location.href = url.href;
    }, 150);
  });

  if (hasFinePointer && dot && ring) {
    function hideCustom() {
      dot.style.opacity = "0";
      ring.style.opacity = "0";
      if (document.body) document.body.classList.remove("mz-cursor-hover");
    }

    function updateCursor(e) {
      if (!document.body) return;
      document.body.classList.add("mz-custom-cursor-active");

      const target = e.target instanceof Element ? e.target : null;
      const activeEl = document.activeElement instanceof Element ? document.activeElement : null;
      const isText = Boolean(
        (target && target.closest("input, textarea, select, [contenteditable='true']")) ||
        (activeEl && activeEl.matches("input, textarea, select, [contenteditable='true']") && target && target.closest("dialog"))
      );

      document.body.classList.toggle("mz-cursor-text", isText);

      if (isText) {
        hideCustom();
        return;
      }

      if (typeof e.clientX === "number" && typeof e.clientY === "number") {
        const x = e.clientX + "px";
        const y = e.clientY + "px";
        dot.style.left = x;
        dot.style.top = y;
        ring.style.left = x;
        ring.style.top = y;
      }
      dot.style.opacity = "1";
      ring.style.opacity = "1";

      const interactive = Boolean(
        target && target.closest("a, button, label[for], [role='button'], .tool-tile, .channel-card, dialog button")
      );
      document.body.classList.toggle("mz-cursor-hover", interactive);
    }

    window.addEventListener("pointermove", updateCursor, { passive: true, capture: true });
    window.addEventListener("pointerover", updateCursor, { passive: true, capture: true });
    document.addEventListener("pointerleave", hideCustom);
    window.addEventListener("blur", hideCustom);
  }
})();
</script>
"""


class ProjectHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, root_dir: Path, **kwargs):
        self.root_dir = root_dir
        super().__init__(*args, directory=str(root_dir), **kwargs)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate")
        self.send_header("Pragma", "no-cache")
        self.send_header("Expires", "0")
        super().end_headers()

    def _resolve_custom_path(self, raw_path: str) -> Path | None:
        clean_path = unquote(urlparse(raw_path).path)
        if not clean_path.startswith("/"):
            clean_path = "/" + clean_path

        if clean_path in SHORT_ROUTES:
            candidate = self.root_dir / SHORT_ROUTES[clean_path]
            if candidate.exists():
                return candidate
            lower_alt = self.root_dir / SHORT_ROUTES[clean_path].lower()
            if lower_alt.exists():
                return lower_alt

        rel = clean_path.lstrip("/")
        if not rel:
            return None

        exact = self.root_dir / rel
        if exact.exists() and exact.is_file():
            return exact

        candidates = [
            exact,
            self.root_dir / "herramientas" / rel,
            self.root_dir / "webs" / rel,
        ]
        for c in candidates:
            if c.exists() and c.is_file():
                return c

        target_name = Path(rel).name.lower()
        for folder in ("herramientas", "webs"):
            folder_path = self.root_dir / folder
            if folder_path.exists():
                for child in folder_path.iterdir():
                    if child.is_file() and child.name.lower() == target_name:
                        return child

        return None

    def translate_path(self, path: str) -> str:
        resolved = self._resolve_custom_path(path)
        if resolved is not None:
            return str(resolved)
        return super().translate_path(path)

    def send_head(self):
        path = self.translate_path(self.path)
        p = Path(path)
        if p.is_file() and p.suffix.lower() in {".html", ".htm"}:
            try:
                raw = p.read_bytes()
                html = raw.decode("utf-8", errors="replace")

                if "mz-dynamic-favicon" not in html:
                    if "</head>" in html:
                        html = html.replace("</head>", FAVICON_HEAD_TAG + "\n</head>", 1)
                    else:
                        html = FAVICON_HEAD_TAG + "\n" + html

                if "mz-suite-enhancement-js" not in html:
                    if "</body>" in html:
                        html = html.replace("</body>", SUITE_ENHANCEMENT_SNIPPET + "\n</body>", 1)
                    else:
                        html += SUITE_ENHANCEMENT_SNIPPET

                encoded = html.encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(encoded)))
                self.end_headers()
                return None if self.command == "HEAD" else io.BytesIO(encoded)
            except OSError:
                self.send_error(404, "File not found")
                return None
        return super().send_head()

    def do_GET(self):
        content = self.send_head()
        if content:
            try:
                self.copyfile(content, self.wfile)
            finally:
                content.close()

    def do_POST(self):
        content_length = int(self.headers.get("Content-Length", "0"))
        body = self.rfile.read(content_length).decode("utf-8", errors="replace") if content_length > 0 else ""
        form_data = parse_qs(body)

        next_target = (
            form_data.get("next", [None])[0]
            or form_data.get("redirect", [None])[0]
            or "/herramientas/portal.html"
        )

        if next_target.startswith("http://") or next_target.startswith("https://"):
            next_target = "/herramientas/portal.html"
        if not next_target.startswith("/"):
            next_target = "/" + next_target

        self.send_response(303)
        self.send_header("Location", next_target)
        self.end_headers()


def main(port: int = 8000, filenames: list[str] | None = None):
    root = Path(__file__).resolve().parent

    if filenames:
        targets = filenames
    else:
        default_start = "herramientas/login.html"
        if not (root / default_start).exists() and (root / "herramientas/portal.html").exists():
            default_start = "herramientas/portal.html"
        targets = [default_start]

    handler = partial(ProjectHandler, root_dir=root)
    server = ThreadingHTTPServer(("127.0.0.1", port), handler)

    base_url = f"http://127.0.0.1:{port}"
    print(f"Servidor activo en {base_url}/ (Ctrl+C para detener)")

    for idx, name in enumerate(targets):
        normalized = name.lstrip("/")
        url = f"{base_url}/{normalized}"
        file_path = root / normalized
        status = "OK" if file_path.exists() else "NO ENCONTRADO"
        print(f"  [{idx + 1}] {url}  -> {status}")
        try:
            webbrowser.open(url, new=0 if idx == 0 else 2)
        except Exception:
            pass

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor detenido.")
    finally:
        server.server_close()


if __name__ == "__main__":
    cli_files = sys.argv[1:] if len(sys.argv) > 1 else None
    main(filenames=cli_files)