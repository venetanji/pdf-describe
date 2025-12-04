"""PDF processing module to convert PDF pages to images."""

import fitz  # PyMuPDF
from pathlib import Path
from typing import List
from PIL import Image
import io


def pdf_to_images(pdf_path: str, output_dir: str = None, dpi: int = 150) -> List[str]:
    """
    Convert each page of a PDF to an image.
    
    Args:
        pdf_path: Path to the PDF file
        output_dir: Directory to save images (optional)
        dpi: Resolution for image conversion (default: 150)
        
    Returns:
        List of paths to the generated images
    """
    pdf_path = Path(pdf_path)
    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF file not found: {pdf_path}")
    
    # Create output directory if specified
    if output_dir:
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
    else:
        output_path = pdf_path.parent / f"{pdf_path.stem}_images"
        output_path.mkdir(parents=True, exist_ok=True)
    
    image_paths = []
    
    # Open PDF
    doc = fitz.open(pdf_path)
    
    try:
        # Convert each page to an image
        for page_num in range(len(doc)):
            page = doc[page_num]
            
            # Render page to an image
            # Calculate zoom factor from DPI (default 72 DPI in PDF)
            zoom = dpi / 72
            mat = fitz.Matrix(zoom, zoom)
            pix = page.get_pixmap(matrix=mat)
            
            # Convert to PIL Image
            img_data = pix.tobytes("png")
            img = Image.open(io.BytesIO(img_data))
            
            # Save image
            image_path = output_path / f"page_{page_num + 1:04d}.png"
            img.save(image_path)
            image_paths.append(str(image_path))
            
    finally:
        doc.close()
    
    return image_paths


def get_pdf_page_count(pdf_path: str) -> int:
    """Get the number of pages in a PDF file."""
    doc = fitz.open(pdf_path)
    count = len(doc)
    doc.close()
    return count
