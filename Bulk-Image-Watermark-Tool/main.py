
from pathlib import Path
from watermark import add_text_watermark

INPUT_FOLDER = Path("input_images")
OUTPUT_FOLDER = Path("output_images")

SUPPORTED_FORMATS = {
    ".jpg", ".jpeg", ".png", ".webp"
}


def main():
    OUTPUT_FOLDER.mkdir(exist_ok=True)

    images = [
        file for file in INPUT_FOLDER.iterdir()
        if file.is_file()
        and file.suffix.lower() in SUPPORTED_FORMATS
    ]

    if not images:
        print("No images found in input_images folder.")
        return

    completed = 0
    failed = 0

    for image in images:
        try:
            output_file = OUTPUT_FOLDER / f"{image.stem}_watermarked.jpg"

            counter = 1
            while output_file.exists():
                output_file = OUTPUT_FOLDER / (
                    f"{image.stem}_watermarked_{counter}.jpg"
                )
                counter += 1

            add_text_watermark(image, output_file)
            completed += 1

        except Exception as error:
            print(f"Failed: {image.name} - {error}")
            failed += 1

    print("\n----- Batch Summary -----")
    print("Completed:", completed)
    print("Failed:", failed)


if __name__ == "__main__":
    main()
