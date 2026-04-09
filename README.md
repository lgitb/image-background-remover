# Image Background Remover

AI-powered image background removal tool.

## Features

- Remove background from images automatically
- Support for PNG, JPG, WEBP formats
- Batch processing support
- Command-line interface

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### Python API

```python
from background_remover import remove_background

# Remove background from an image file
remove_background("input.png", "output.png")

# Remove background from a PIL Image
from PIL import Image
from background_remover import remove_background_from_image
img = Image.open("input.png")
result = remove_background_from_image(img)
result.save("output.png")
```

### Command Line

```bash
python main.py input.png output.png
python main.py --batch ./images/
```

## Requirements

- Python 3.8+
- rembg
- PIL (Pillow)
- onnxruntime

## License

MIT
