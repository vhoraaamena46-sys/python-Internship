
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path


def add_text_watermark(image_path, output_path, text="ARHAM", opacity=255):
    image = Image.open(image_path).convert("RGBA")

    watermark_layer = Image.new("RGBA", image.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(watermark_layer)

    font_size = max(30, image.width // 12)

    try:
        font = ImageFont.truetype("arialbd.ttf", font_size)
    except OSError:
        font = ImageFont.load_default()

    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    margin = 20
    x = image.width - text_width - margin
    y = image.height - text_height - margin

    draw.text(
        (x, y),
        text,
        font=font,
        fill=(255, 255, 255, opacity)
    )

    result = Image.alpha_composite(image, watermark_layer)

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    result.convert("RGB").save(output_path, quality=95)

    print(f"Watermark added: {output_path}")
