import html
from pathlib import Path
import shutil
import sys
from urllib.parse import quote

root = Path(__file__).resolve().parent.parent
output = Path(sys.argv[1]).resolve()
simulations = root / "simulaciones"

if output == root or root in output.parents:
    raise SystemExit("La carpeta de salida debe estar fuera del repositorio.")

if output.exists() and any(output.iterdir()):
    raise SystemExit("La carpeta de salida ya existe y no está vacía.")
output.mkdir(parents=True)
shutil.copy2(root / "index.html", output / "index.html")
shutil.copytree(simulations, output / "simulaciones")

files = sorted(simulations.rglob("*.html"), key=lambda path: path.as_posix().lower())
items = "\n".join(
    '<li><a href="simulaciones/{}">{}</a></li>'.format(
        quote(path.relative_to(simulations).as_posix(), safe="/"),
        html.escape(path.relative_to(simulations).as_posix()),
    )
    for path in files
)
if not items:
    items = "<li>Aún no hay simulaciones.</li>"

page = """<!doctype html>
<html lang="es">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Simulaciones</title>
<style>
  body { max-width: 48rem; margin: 4rem auto; padding: 0 1rem; font: 1.1rem system-ui, sans-serif; }
  a { color: #0759b5; }
</style>
<h1>Simulaciones</h1>
<ul>__ITEMS__</ul>
<p><a href="index.html">Volver al inicio</a></p>
</html>
""".replace("__ITEMS__", items)
(output / "simulaciones.html").write_text(page, encoding="utf-8")
