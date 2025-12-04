# pdf-describe

Extract and describe PDF presentation slides using AI vision models with structured outputs.

This tool converts PDF presentations into images and uses vision-capable LLMs to generate structured descriptions for each slide, including a brief summary for outlining and detailed descriptions.

## Features

- 🎯 **PDF to Images**: Converts each PDF page to high-quality images
- 🤖 **AI-Powered Descriptions**: Uses vision-capable LLMs with structured output parsing
- 📋 **Structured Output**: Generates JSON with summaries and detailed descriptions
- 🚀 **Easy to Use**: Run with `uvx` without installation
- 💼 **Presentation Outline**: Automatically creates an outline from slide summaries
- 🔌 **Flexible API**: Works with OpenAI, local LLMs (like LM Studio), or any OpenAI-compatible endpoint

## Installation

### Using uvx (Recommended)

No installation needed! Just run directly:

```bash
uvx pdf-describe presentation.pdf
```

### Traditional Installation

```bash
pip install pdf-describe
```

Or install from source:

```bash
git clone <repository-url>
cd pdf-describe
pip install -e .
```

## Prerequisites

### Option 1: OpenAI API

Set your OpenAI API key:

```bash
# Linux/Mac
export OPENAI_API_KEY="your_api_key_here"

# Windows PowerShell
$env:OPENAI_API_KEY="your_api_key_here"
```

### Option 2: Local LLM (e.g., LM Studio)

Run a local vision model and set the base URL:

```bash
# Linux/Mac
export OPENAI_BASE_URL="http://localhost:1234/v1"

# Windows PowerShell
$env:OPENAI_BASE_URL="http://localhost:1234/v1"
```

## Usage

### Basic Usage with OpenAI

```bash
uvx pdf-describe presentation.pdf
```

### Using Local LLM (LM Studio)

```bash
# Set the local endpoint
$env:OPENAI_BASE_URL="http://localhost:1234/v1"
uvx pdf-describe presentation.pdf
```

Or pass it directly:

```bash
uvx pdf-describe presentation.pdf --base-url http://localhost:1234/v1
```

### Custom Output File

```bash
uvx pdf-describe presentation.pdf --output results.json
```

### Using a Different Model

```bash
uvx pdf-describe presentation.pdf --model gpt-4o
```

### Keep Extracted Images

```bash
uvx pdf-describe presentation.pdf --keep-images
```

### Custom DPI for Images

```bash
uvx pdf-describe presentation.pdf --dpi 200
```

### All Options

```bash
uvx pdf-describe --help
```

## Output Format

The tool generates a JSON file with the following structure:

```json
{
  "source_pdf": "/path/to/presentation.pdf",
  "total_pages": 10,
  "model": "gpt-4.1",
  "outline": [
    {
      "page": 1,
      "summary": "Introduction to Machine Learning"
    },
    {
      "page": 2,
      "summary": "Types of ML Algorithms"
    }
  ],
  "slides": [
    {
      "page": 1,
      "summary": "Introduction to Machine Learning",
      "description": "The slide shows a title 'Introduction to Machine Learning' with a subtitle explaining the basics. It includes a diagram showing the relationship between AI, ML, and Deep Learning..."
    }
  ]
}
```

## Examples

```bash
# Process with OpenAI
uvx pdf-describe my-presentation.pdf -o output.json

# Use local LM Studio server
uvx pdf-describe slides.pdf --base-url http://localhost:1234/v1

# Use a specific model with higher resolution
uvx pdf-describe deck.pdf --model gpt-4o --dpi 200

# Keep the extracted images for manual inspection
uvx pdf-describe deck.pdf --keep-images
```

## How It Works

1. **PDF Extraction**: Uses PyMuPDF to convert each PDF page to a PNG image
2. **Image Encoding**: Encodes images as base64 for API transmission
3. **Structured Output**: Uses Pydantic models with OpenAI's structured output API for reliable parsing
4. **JSON Compilation**: Compiles all information into a structured JSON file with an outline section

## Requirements

- Python 3.10+
- API key (OpenAI) or local LLM server (LM Studio, etc.)
- Internet connection (for cloud API calls)

## Dependencies

- `pymupdf`: PDF processing
- `pillow`: Image handling
- `openai`: OpenAI API client (works with compatible endpoints)
- `pydantic`: Structured output validation
- `typer`: CLI interface
- `rich`: Beautiful terminal output

## Development

```bash
# Clone the repository
git clone <repository-url>
cd pdf-describe

# Install in development mode
pip install -e .

# Run locally
python -m pdf_describe.cli presentation.pdf
```

## Environment Variables

- `OPENAI_API_KEY`: Your OpenAI API key (required for OpenAI)
- `OPENAI_BASE_URL`: Custom API endpoint (e.g., `http://localhost:1234/v1` for LM Studio)

## License

MIT License

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
