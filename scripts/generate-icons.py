from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "android" / "app" / "src" / "main" / "res"
SRC = ROOT / "assets" / "icon.png"

img = Image.open(SRC).convert("RGBA")
side = min(img.size)
left = (img.width - side) // 2
top = (img.height - side) // 2
img = img.crop((left, top, left + side, top + side))

# Ícones legados para diferentes densidades
sizes = {
    "mipmap-mdpi": 48,
    "mipmap-hdpi": 72,
    "mipmap-xhdpi": 96,
    "mipmap-xxhdpi": 144,
    "mipmap-xxxhdpi": 192,
}
for folder, size in sizes.items():
    d = RES / folder
    d.mkdir(parents=True, exist_ok=True)
    icon = img.resize((size, size), Image.Resampling.LANCZOS)
    icon.save(d / "ic_launcher.png")
    icon.save(d / "ic_launcher_round.png")

# Ícone adaptativo para Android 8+
drawable = RES / "drawable"
drawable.mkdir(parents=True, exist_ok=True)
# Mantém o desenho dentro da área segura do ícone adaptativo
canvas = Image.new("RGBA", (432, 432), (0, 0, 0, 0))
foreground = img.resize((340, 340), Image.Resampling.LANCZOS)
canvas.alpha_composite(foreground, ((432 - 340) // 2, (432 - 340) // 2))
canvas.save(drawable / "ic_launcher_foreground.png")

(drawable / "ic_launcher_background.xml").write_text(
    '<?xml version="1.0" encoding="utf-8"?>\n'
    '<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">\n'
    '    <solid android:color="#102313" />\n'
    '</shape>\n',
    encoding="utf-8"
)

adaptive = RES / "mipmap-anydpi-v26"
adaptive.mkdir(parents=True, exist_ok=True)
(adaptive / "ic_launcher.xml").write_text(
    '<?xml version="1.0" encoding="utf-8"?>\n'
    '<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">\n'
    '    <background android:drawable="@drawable/ic_launcher_background" />\n'
    '    <foreground android:drawable="@drawable/ic_launcher_foreground" />\n'
    '</adaptive-icon>\n',
    encoding="utf-8"
)
(adaptive / "ic_launcher_round.xml").write_text(
    '<?xml version="1.0" encoding="utf-8"?>\n'
    '<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">\n'
    '    <background android:drawable="@drawable/ic_launcher_background" />\n'
    '    <foreground android:drawable="@drawable/ic_launcher_foreground" />\n'
    '</adaptive-icon>\n',
    encoding="utf-8"
)

print("Ícones do Campo Minado gerados com sucesso.")
