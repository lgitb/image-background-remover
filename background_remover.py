"""
Image Background Remover Module
"""
from PIL import Image
from rembg import remove


def remove_background(input_path: str, output_path: str) -> None:
    """
    Remove background from an image file.
    
    Args:
        input_path: Path to input image
        output_path: Path to save output image
    """
    with Image.open(input_path) as img:
        # Remove background
        result = remove(img)
        # Save result (RGBA -> RGB if needed for JPG)
        if output_path.lower().endswith('.jpg') or output_path.lower().endswith('.jpeg'):
            result = result.convert('RGB')
        result.save(output_path)


def remove_background_from_image(img: Image.Image) -> Image.Image:
    """
    Remove background from a PIL Image.
    
    Args:
        img: PIL Image object
        
    Returns:
        PIL Image with transparent background
    """
    return remove(img)
