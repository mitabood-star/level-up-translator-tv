from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

res = Path("app/src/main/res")
icon = Image.open(res / "mipmap-xxxhdpi/ic_launcher.png").convert("RGBA")

for density, size in [
    ("xhdpi", 96),
    ("xxhdpi", 144),
    ("xxxhdpi", 192)
]:
    icon.resize(
        (size, size), Image.Resampling.LANCZOS
    ).save(res / f"mipmap-{density}/ic_launcher.png")

banner = Image.new("RGB", (320, 180), "#080A08")
logo = icon.resize((104, 104), Image.Resampling.LANCZOS)
banner.paste(logo, (12, 38), logo)

draw = ImageDraw.Draw(banner)
font = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

draw.text((125, 54), "LEVEL UP",
          font=ImageFont.truetype(font, 28),
          fill="#AAFF00")

draw.text((125, 92), "TRANSLATOR",
          font=ImageFont.truetype(font, 19),
          fill="#FFFFFF")

draw.rectangle((125, 124, 300, 126), fill="#AAFF00")

banner.save(res / "drawable-xhdpi/banner.png")
print("LEVEL UP BRANDING READY")
