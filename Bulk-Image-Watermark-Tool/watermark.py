
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageColor

SUPPORTED = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".gif"}


def load_font(size):
    candidates = [
        "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/segoeui.ttf",
    ]

    for candidate in candidates:
        if Path(candidate).exists():
            try:
                return ImageFont.truetype(candidate, size)
            except OSError:
                pass

    return ImageFont.load_default()


def parse_color(value):
    try:
        return ImageColor.getrgb(value)
    except (ValueError, TypeError):
        return (255, 255, 255)


def draw_text(draw, xy, text, font, fill):
    draw.text(xy, text, font=font, fill=fill)


# CREATE TEXT WATERMARK
def make_text_layer(
    text,
    font_size,
    color,
    opacity,
    angle,
    blur_strength=0,
    glow=False,
    glow_color="#00C8FF",
    shadow=True,
    background_enabled=False,
    background_color="#10152B",
    piping=False,
    piping_color="#00C8FF"
):
    if not text:
        return Image.new("RGBA", (1, 1), (0, 0, 0, 0))

    font = load_font(max(8, int(font_size)))

    probe = Image.new("RGBA", (10, 10))
    bbox = ImageDraw.Draw(probe).textbbox(
        (0, 0), text, font=font
    )

    pad = max(16, int(font_size * 0.5))

    tw = max(1, bbox[2] - bbox[0])
    th = max(1, bbox[3] - bbox[1])

    layer = Image.new(
        "RGBA",
        (tw + pad * 2, th + pad * 2),
        (0, 0, 0, 0)
    )

    draw = ImageDraw.Draw(layer)

    x = pad - bbox[0]
    y = pad - bbox[1]

    alpha = max(0, min(255, int(opacity)))
    rgb = parse_color(color)

    # BACKGROUND
    if background_enabled:
        bg = parse_color(background_color)

        draw.rounded_rectangle(
            (1, 1, layer.width - 2, layer.height - 2),
            radius=max(8, font_size // 4),
            fill=(*bg, min(190, alpha))
        )

    # GLOW EFFECT
    if glow:
        glow_layer = Image.new(
            "RGBA", layer.size, (0, 0, 0, 0)
        )

        glow_draw = ImageDraw.Draw(glow_layer)

        glow_draw.text(
            (x, y),
            text,
            font=font,
            fill=(*parse_color(glow_color), alpha)
        )

        glow_layer = glow_layer.filter(
            ImageFilter.GaussianBlur(
                max(2, int(font_size / 7))
            )
        )

        layer.alpha_composite(glow_layer)

    # SHADOW EFFECT
    if shadow:
        draw.text(
            (x + 3, y + 3),
            text,
            font=font,
            fill=(0, 0, 0, min(190, alpha))
        )

    # MAIN TEXT
    draw_text(
        draw,
        (x, y),
        text,
        font,
        (*rgb, alpha)
    )

    # PIPING LINES
    if piping:
        line_color = (
            *parse_color(piping_color),
            alpha
        )

        line_width = max(2, font_size // 25)

        draw.line(
            (5, layer.height - 5,
             layer.width - 5, layer.height - 5),
            fill=line_color,
            width=line_width
        )

        draw.line(
            (5, 5, 5, layer.height - 5),
            fill=line_color,
            width=line_width
        )

        draw.line(
            (layer.width - 5, 5,
             layer.width - 5, layer.height - 5),
            fill=line_color,
            width=line_width
        )

    # ROTATION
    if angle:
        layer = layer.rotate(
            angle,
            expand=True,
            resample=Image.Resampling.BICUBIC
        )

    # BLUR
    if blur_strength > 0:
        layer = layer.filter(
            ImageFilter.GaussianBlur(
                int(blur_strength)
            )
        )

    return layer


# CALCULATE WATERMARK POSITION
def position_xy(position, base_size, mark_size):
    base_width, base_height = base_size
    mark_width, mark_height = mark_size

    position = position.lower().replace("_", " ").strip()

    if position == "top left":
        x, y = 20, 20

    elif position == "top":
        x = (base_width - mark_width) // 2
        y = 20

    elif position == "top right":
        x = base_width - mark_width - 20
        y = 20

    elif position == "left":
        x = 20
        y = (base_height - mark_height) // 2

    elif position == "right":
        x = base_width - mark_width - 20
        y = (base_height - mark_height) // 2

    elif position == "bottom left":
        x = 20
        y = base_height - mark_height - 20

    elif position == "bottom":
        x = (base_width - mark_width) // 2
        y = base_height - mark_height - 20

    elif position == "bottom right":
        x = base_width - mark_width - 20
        y = base_height - mark_height - 20

    else:
        x = (base_width - mark_width) // 2
        y = (base_height - mark_height) // 2

    return (int(x), int(y))


# ADD WATERMARK TO IMAGE
def add_mark(
    base,
    mark,
    position="Center",
    repeat=False,
    spacing=1.8,
    offset_x=0,
    offset_y=0
):
    base = base.convert("RGBA")

    overlay = Image.new(
        "RGBA",
        base.size,
        (0, 0, 0, 0)
    )

    mark_width, mark_height = mark.size
    base_width, base_height = base.size

    if repeat:
        step_x = max(
            mark_width + 10,
            int(mark_width * spacing)
        )

        step_y = max(
            mark_height + 10,
            int(mark_height * spacing)
        )

        start_x = -mark_width
        start_y = -mark_height

        for y in range(start_y, base_height, step_y):
            for x in range(start_x, base_width, step_x):
                overlay.alpha_composite(
                    mark,
                    (x + int(offset_x), y + int(offset_y))
                )

    else:
        x, y = position_xy(
            position,
            base.size,
            mark.size
        )

        overlay.alpha_composite(
            mark,
            (
                x + int(offset_x),
                y + int(offset_y)
            )
        )

    return Image.alpha_composite(base, overlay)


# APPLY ALL WATERMARK EFFECTS
def apply_to_frame(frame, settings):
    base = frame.convert("RGBA")

    # TEXT WATERMARK
    text = settings.get("text", "")

    if text:
        mark = make_text_layer(
            text=text,
            font_size=settings.get("font_size", 48),
            color=settings.get("color", "#FFFFFF"),
            opacity=settings.get("opacity", 170),
            angle=settings.get("angle", 0),
            blur_strength=(
                settings.get("blur_strength", 0)
                if settings.get("blur", False)
                else 0
            ),
            glow=settings.get("glow", False),
            glow_color=settings.get(
                "glow_color", "#00C8FF"
            ),
            shadow=settings.get("shadow", True),
            background_enabled=settings.get(
                "background_enabled", False
            ),
            background_color=settings.get(
                "background_color", "#10152B"
            ),
            piping=settings.get("piping", False),
            piping_color=settings.get(
                "piping_color", "#00C8FF"
            )
        )

        base = add_mark(
            base,
            mark,
            settings.get("position", "Center"),
            settings.get("repeat", False),
            settings.get("spacing", 1.8),
            settings.get("offset_x", 0),
            settings.get("offset_y", 0)
        )

    # LOGO WATERMARK
    logo_path = settings.get("logo_path")

    if logo_path and Path(logo_path).exists():
        with Image.open(logo_path) as logo_source:
            logo = logo_source.convert("RGBA")

        logo.thumbnail(
            (
                max(30, base.width // 5),
                max(30, base.height // 5)
            ),
            Image.Resampling.LANCZOS
        )

        opacity = max(
            0,
            min(255, int(settings.get("opacity", 170)))
        )

        alpha = logo.getchannel("A").point(
            lambda value: int(value * opacity / 255)
        )

        logo.putalpha(alpha)

        logo_layer = Image.new(
            "RGBA",
            base.size,
            (0, 0, 0, 0)
        )

        logo_layer.alpha_composite(
            logo,
            position_xy(
                settings.get("logo_position", "Bottom Right"),
                base.size,
                logo.size
            )
        )

        base = Image.alpha_composite(
            base,
            logo_layer
        )

    return base


# CREATE IMAGE PREVIEW
def create_preview(
    image_path,
    settings,
    max_size=(760, 520)
):
    with Image.open(image_path) as source:
        source.seek(0)
        frame = source.convert("RGBA")

    result = apply_to_frame(
        frame,
        settings
    )

    result.thumbnail(
        max_size,
        Image.Resampling.LANCZOS
    )

    return result.convert("RGB")


# SAVE WATERMARKED IMAGE
def save_watermarked(input_path, output_path, settings):
    input_path = Path(input_path)
    output_path = Path(output_path)

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with Image.open(input_path) as source:

        is_gif = (
            input_path.suffix.lower() == ".gif"
            and getattr(source, "is_animated", False)
        )

        if is_gif:
            frames = []
            durations = []

            for frame in source:
                result = apply_to_frame(
                    frame.copy(),
                    settings
                )

                frames.append(result.convert("RGB"))

                durations.append(
                    frame.info.get(
                        "duration",
                        source.info.get("duration", 100)
                    )
                )

            if not frames:
                raise ValueError(
                    "The GIF has no readable frames."
                )

            frames[0].save(
                output_path,
                save_all=True,
                append_images=frames[1:],
                duration=durations,
                loop=source.info.get("loop", 0),
                optimize=False
            )

        else:
            result = apply_to_frame(
                source.convert("RGBA"),
                settings
            )

            ext = output_path.suffix.lower()

            if ext in {".jpg", ".jpeg"}:
                result.convert("RGB").save(
                    output_path,
                    quality=95
                )

            elif ext == ".webp":
                result.save(
                    output_path,
                    quality=95
                )

            else:
                result.save(output_path)
