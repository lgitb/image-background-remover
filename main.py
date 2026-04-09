#!/usr/bin/env python3
"""
Image Background Remover - CLI Tool
"""
import os
import sys
import click
from pathlib import Path
from PIL import Image
from background_remover import remove_background, remove_background_from_image


@click.group()
def cli():
    """Image Background Remover Tool"""
    pass


@cli.command()
@click.argument('input_path', type=click.Path(exists=True))
@click.argument('output_path', type=click.Path())
def single(input_path, output_path):
    """Remove background from a single image."""
    click.echo(f"Processing: {input_path}")
    remove_background(input_path, output_path)
    click.echo(f"Saved to: {output_path}")


@cli.command()
@click.argument('input_dir', type=click.Path(exists=True))
@click.option('--output-dir', '-o', type=click.Path(), help='Output directory (default: input_dir/removed)')
def batch(input_dir, output_dir):
    """Batch process all images in a directory."""
    if output_dir is None:
        output_dir = os.path.join(input_dir, 'removed')
    
    os.makedirs(output_dir, exist_ok=True)
    
    extensions = {'.png', '.jpg', '.jpeg', '.webp', '.bmp'}
    processed = 0
    
    for filename in os.listdir(input_dir):
        ext = Path(filename).suffix.lower()
        if ext not in extensions:
            continue
        
        input_path = os.path.join(input_dir, filename)
        output_path = os.path.join(output_dir, f"no_bg_{filename}")
        
        try:
            click.echo(f"Processing: {filename}")
            remove_background(input_path, output_path)
            processed += 1
        except Exception as e:
            click.echo(f"Error processing {filename}: {e}")
    
    click.echo(f"\nDone! Processed {processed} images.")


if __name__ == '__main__':
    cli()
