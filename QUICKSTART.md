# Quick Start Guide

## Setup Options

### Option 1: Using OpenAI

1. **Set your OpenAI API key**:
   ```powershell
   $env:OPENAI_API_KEY="sk-your_api_key_here"
   ```

### Option 2: Using Local LLM (LM Studio)

1. **Start LM Studio** and load a vision-capable model
2. **Start the local server** (usually on port 1234)
3. **Set the base URL**:
   ```powershell
   $env:OPENAI_BASE_URL="http://localhost:1234/v1"
   ```

## Installation (Optional)

If developing locally:
```powershell
pip install -e .
```

## Usage Examples

### Run with uvx (no installation needed)
```powershell
# With OpenAI
$env:OPENAI_API_KEY="sk-..."
uvx pdf-describe your-presentation.pdf

# With local LLM
$env:OPENAI_BASE_URL="http://localhost:1234/v1"
uvx pdf-describe your-presentation.pdf
```

### Run locally during development
```powershell
python -m pdf_describe.cli your-presentation.pdf
```

### Common use cases
```powershell
# Basic usage
uvx pdf-describe slides.pdf

# Custom output file
uvx pdf-describe slides.pdf -o output.json

# Use specific model
uvx pdf-describe slides.pdf --model gpt-4o

# Use local LM Studio
uvx pdf-describe slides.pdf --base-url http://localhost:1234/v1

# Keep extracted images
uvx pdf-describe slides.pdf --keep-images

# Higher resolution images
uvx pdf-describe slides.pdf --dpi 200
```

## Testing

Create a test PDF or use an existing PowerPoint converted to PDF, then run:

```powershell
uvx pdf-describe test-presentation.pdf
```

The output JSON will contain:
- `outline`: Brief summaries of each slide
- `slides`: Full descriptions with page numbers

## Structured Output

The tool uses Pydantic models for reliable structured output:
- Guaranteed JSON format
- Type validation
- Consistent field names (`summary` and `description`)
