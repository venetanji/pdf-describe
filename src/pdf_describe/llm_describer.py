"""LLM interface for describing images using structured outputs."""

import os
import base64
from pathlib import Path
from typing import Any
from pydantic import BaseModel
from openai import OpenAI


class SlideDescription(BaseModel):
    """Structured output for slide description."""
    summary: str
    description: str


class ImageDescriber:
    """Describe images using a vision-capable LLM with structured output."""
    
    def __init__(
        self,
        model: str = "gpt-4.1",
        base_url: str = None,
        api_key: str = None
    ):
        """
        Initialize the image describer.
        
        Args:
            model: Model ID to use (default: gpt-4.1)
            base_url: API endpoint (defaults to OPENAI_BASE_URL env var or OpenAI default)
            api_key: API key for authentication (defaults to OPENAI_API_KEY env var)
        """
        self.model = model
        
        # Get base_url from env var or parameter
        self.base_url = base_url or os.getenv("OPENAI_BASE_URL")
        
        # Get API key from env var or parameter
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        
        # Initialize OpenAI client
        client_kwargs = {}
        if self.base_url:
            client_kwargs["base_url"] = self.base_url
        if self.api_key:
            client_kwargs["api_key"] = self.api_key
            
        self.client = OpenAI(**client_kwargs)
    
    def _encode_image(self, image_path: str) -> str:
        """Encode image to base64."""
        with open(image_path, "rb") as image_file:
            return base64.b64encode(image_file.read()).decode("utf-8")
    
    def _get_image_mime_type(self, image_path: str) -> str:
        """Get MIME type from image extension."""
        ext = Path(image_path).suffix.lower()
        mime_types = {
            ".png": "image/png",
            ".jpg": "image/jpeg",
            ".jpeg": "image/jpeg",
            ".gif": "image/gif",
            ".webp": "image/webp"
        }
        return mime_types.get(ext, "image/jpeg")
    
    def describe_slide(self, image_path: str, page_number: int) -> dict[str, Any]:
        """
        Describe a presentation slide image.
        
        Args:
            image_path: Path to the slide image
            page_number: Page/slide number
            
        Returns:
            Dictionary with 'page', 'summary', and 'description' fields
        """
        # Encode image
        base64_image = self._encode_image(image_path)
        mime_type = self._get_image_mime_type(image_path)
        
        system_prompt = """You are an AI assistant that analyzes presentation slides.
For each slide image, provide:
1. A very short summary (5-10 words) suitable for an outline
2. A detailed description of the slide content, including text, visuals, and key points"""
        
        try:
            # Create the structured output request
            response = self.client.chat.completions.parse(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": f"Analyze slide {page_number}:"},
                            {
                                "type": "image_url",
                                "image_url": {"url": f"data:{mime_type};base64,{base64_image}"},
                            },
                        ],
                    }
                ],
                response_format=SlideDescription
            )
            
            # Extract parsed output
            slide_data = response.choices[0].message.parsed
            
            return {
                "page": page_number,
                "summary": slide_data.summary,
                "description": slide_data.description
            }
                
        except Exception as e:
            return {
                "page": page_number,
                "summary": f"Error: {str(e)}",
                "description": f"Failed to analyze slide: {str(e)}"
            }
