import re
from pathlib import Path

carpeta = Path(".")
candidatos = sorted(carpeta.glob("*Portada*.html"))
if not candidatos:
    raise FileNotFoundError("No encontré ningún archivo *Portada*.html en la carpeta actual.")

html_path = candidatos[0]
out_path = carpeta / "portada_local.html"

html = html_path.read_text(encoding="utf-8", errors="ignore")

html, n1 = re.subn(
    r"\./Portada - Lucho y Compañ[ií]a_files/",
    "assets/img/",
    html,
)

html, n2 = re.subn(
    r"https:\\/\\/lucho\.com\.do\\/wp-content\\/uploads\\/[^\"'\\]+",
    lambda m: "assets/img/uploads/" + m.group(0).split("/")[-1],
    html,
)

html, n3 = re.subn(
    r"https:\\/\\/i\.ytimg\.com\\/vi\\/([^/\\]+)\\/([^\"'\\]+)",
    r"assets/img/videos/\1_\2",
    html,
)
html, n4 = re.subn(
    r"https://i\.ytimg\.com/vi/([^/]+)/([^\"']+)",
    r"assets/img/videos/\1_\2",
    html,
)
out_path = Path(r"C:\Temp\portada_local.html")
out_path.parent.mkdir(parents=True, exist_ok=True)
out_path.write_text(html, encoding="utf-8")

print(f"Origen: {html_path.name}")
print(f"Generado: {out_path}")
print(f"Reemplazos -> carpeta: {n1}, uploads: {n2}, yt_json: {n3}, yt_html: {n4}")