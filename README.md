# solar-core-extract

Isolates and maps the top one percent brightest highlights from an image.

## Overview

This project loads a static color image, computes the grayscale intensity of every pixel, determines the threshold for the top 1% brightest pixels, and plots them as white points against a completely black canvas. It runs completely headless, making it suitable for server environments and automated pipelines.

## Requirements

- Python 3.8+
- OpenCV (Headless)
- NumPy

## Installation & Running

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the script:
   ```bash
   python main.py
   ```

If no `input.png` is present in the directory, the script will automatically generate a synthetic test image with glowing highlights, process it, and save the result to `output_highlights.png`.