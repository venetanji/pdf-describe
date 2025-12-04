"""CLI interface for pdf-describe."""

import typer
from pathlib import Path
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn
from typing import Optional
import json

from .pdf_processor import pdf_to_images, get_pdf_page_count
from .llm_describer import ImageDescriber

app = typer.Typer(help="Extract and describe PDF presentation slides using AI")
console = Console()


@app.command()
def process(
    pdf_path: str = typer.Argument(..., help="Path to the PDF file"),
    output: Optional[str] = typer.Option(None, "--output", "-o", help="Output JSON file path"),
    model: str = typer.Option("gpt-4.1", "--model", "-m", help="Model to use for descriptions"),
    base_url: Optional[str] = typer.Option(None, "--base-url", help="API base URL (or set OPENAI_BASE_URL env var)"),
    api_key: Optional[str] = typer.Option(None, "--api-key", help="API key (or set OPENAI_API_KEY env var)"),
    keep_images: bool = typer.Option(False, "--keep-images", help="Keep extracted images after processing"),
    dpi: int = typer.Option(150, "--dpi", help="Image resolution for conversion"),
):
    """
    Process a PDF presentation and generate structured descriptions for each slide.
    """
    pdf_file = Path(pdf_path)
    
    if not pdf_file.exists():
        console.print(f"[red]Error:[/red] PDF file not found: {pdf_path}")
        raise typer.Exit(1)
    
    # Determine output path
    if output:
        output_file = Path(output)
    else:
        output_file = pdf_file.parent / f"{pdf_file.stem}_descriptions.json"
    
    try:
        # Get page count
        page_count = get_pdf_page_count(str(pdf_file))
        console.print(f"[blue]Processing PDF:[/blue] {pdf_file.name} ({page_count} pages)")
        
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console,
        ) as progress:
            # Step 1: Convert PDF to images
            task1 = progress.add_task("Converting PDF to images...", total=None)
            image_paths = pdf_to_images(str(pdf_file), dpi=dpi)
            progress.remove_task(task1)
            console.print(f"[green]✓[/green] Extracted {len(image_paths)} images")
            
            # Step 2: Initialize LLM describer
            task2 = progress.add_task("Initializing AI model...", total=None)
            describer = ImageDescriber(model=model, base_url=base_url, api_key=api_key)
            progress.remove_task(task2)
            console.print(f"[green]✓[/green] Using model: {model}")
            if base_url:
                console.print(f"[dim]API endpoint: {base_url}[/dim]")
            
            # Step 3: Process each image
            results = []
            
            for idx, img_path in enumerate(image_paths, 1):
                task3 = progress.add_task(
                    f"Analyzing slide {idx}/{len(image_paths)}...", 
                    total=None
                )
                result = describer.describe_slide(img_path, idx)
                results.append(result)
                progress.remove_task(task3)
                
                # Show what we found
                summary = result.get("summary", "")
                if not summary.startswith("Error"):
                    console.print(f"[green]✓[/green] Slide {idx}: {summary}")
                else:
                    console.print(f"[red]✗[/red] Slide {idx}: {summary}")
            
            console.print(f"\n[green]✓[/green] Analyzed all {len(results)} slides")
        
        # Step 4: Generate output
        output_data = {
            "source_pdf": str(pdf_file.absolute()),
            "total_pages": page_count,
            "model": model,
            "outline": [
                {
                    "page": r["page"],
                    "summary": r["summary"]
                }
                for r in results
            ],
            "slides": results
        }
        
        # Save to JSON
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(output_data, f, indent=2, ensure_ascii=False)
        
        console.print(f"\n[green]Success![/green] Output saved to: {output_file}")
        
        # Show outline
        console.print("\n[blue]Presentation Outline:[/blue]")
        for item in output_data["outline"]:
            console.print(f"  Page {item['page']}: {item['summary']}")
        
        # Clean up images if requested
        if not keep_images:
            import shutil
            images_dir = Path(image_paths[0]).parent
            if images_dir.exists() and images_dir.name.endswith("_images"):
                shutil.rmtree(images_dir)
                console.print(f"\n[dim]Cleaned up temporary images[/dim]")
        
    except Exception as e:
        console.print(f"\n[red]Error:[/red] {str(e)}")
        import traceback
        console.print(f"[dim]{traceback.format_exc()}[/dim]")
        raise typer.Exit(1)


@app.command()
def version():
    """Show version information."""
    from . import __version__
    console.print(f"pdf-describe version {__version__}")


if __name__ == "__main__":
    app()
