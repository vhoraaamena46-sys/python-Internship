# Bulk Image Watermark Tool

## Project Overview

The Bulk Image Watermark Tool is a Python-based project that adds text watermarks to multiple images automatically.

It helps users protect their images by adding a customizable text watermark such as **ARHAM**.

## Features

- Add text watermarks to multiple images.
- Customize watermark text.
- Large and bold watermark text.
- White watermark with adjustable opacity.
- Automatically saves watermarked images.
- Keeps original images unchanged.
- Supports JPG, JPEG, PNG, and WEBP images.
- Displays completed and failed image counts.

## Technologies Used

- Python 3
- Pillow (PIL)
- pathlib

## Project Structure

```text
B- Bulk-Image-Watermark-Tool/
│
├── main.py
├── watermark.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── input_images/
├── output_images/
└── venv/
```

## Installation

1. Clone or download the project.
2. Open the project folder in VS Code.
3. Create and activate a virtual environment:

```bash
python -m venv venv
```

4. Install the required library:

```bash
python -m pip install -r requirements.txt
```

## How to Use

1. Put your images inside the `input_images` folder.
2. Open the terminal in VS Code.
3. Run the following command:

```bash
python main.py
```

4. Find the watermarked images inside the `output_images` folder.

## Example Watermark

Watermark Text: **ARHAM**

Position: Bottom Right

Color: White

Style: Bold

## Output

The tool processes all supported images and displays a summary showing:

- Total completed images.
- Total failed images.

## Project Purpose

The purpose of this project is to learn Python image processing and automate the process of adding watermarks to multiple images.

## Author

**Aamenah Aiyubbhai Vhora**

**SPU ID:** 2024008407