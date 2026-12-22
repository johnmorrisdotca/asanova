"""Build a compact standalone offline proof viewer with both fonts embedded."""
import base64
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[1]
demo = (root / "demo.html").read_text()
for style in ("Regular", "Bold"):
    path = f"fonts/Asanova-{style}.woff2"
    url = "data:font/woff2;base64," + base64.b64encode((root / path).read_bytes()).decode()
    demo = demo.replace(path, url)
demo = demo.replace('<a href="examples/labels.html">SPX / 使用例</a>', '<a href="#licence">OFL 1.1</a>')
licence = '<details id="licence"><summary>Licence</summary><pre style="white-space:pre-wrap">' + (root / "OFL.txt").read_text() + '</pre></details>'
demo = demo.replace('</footer>', '</footer>'+licence)
Path(sys.argv[1]).write_text(demo)
