"""
Generate animated GIF from PDFs with zoom and pan effects.
PDFs should be placed in 'gifPDFs' folder.
"""

import os
from pdf2image import convert_from_path
from PIL import Image
import glob
import random

# Configuration
PDF_FOLDER = 'gifPDFs'
OUTPUT_GIF = 'assets/home_animation.gif'
FRAME_DURATION = 60  # milliseconds per frame
IMAGE_WIDTH = 1600
IMAGE_HEIGHT = 900

def load_pdfs(folder):
    """Load all PDFs from folder."""
    pdf_files = sorted(glob.glob(os.path.join(folder, '*.pdf')))
    print(f"✓ Found {len(pdf_files)} PDFs")
    return pdf_files

def pdf_to_images(pdf_path, dpi=100):
    """Convert PDF to images."""
    try:
        images = convert_from_path(pdf_path, dpi=dpi)
        print(f"  ✓ Loaded {len(images)} page(s) from {os.path.basename(pdf_path)}")
        return images
    except Exception as e:
        print(f"  ✗ Error loading {pdf_path}: {e}")
        return []

def crop_and_resize(image, crop_box=None, target_width=1200, target_height=900):
    """Crop and resize image to target size."""
    # Convert to RGB if necessary
    if image.mode != 'RGB':
        image = image.convert('RGB')
    
    # Crop if specified
    if crop_box:
        image = image.crop(crop_box)
    
    # Resize to target
    image = image.resize((target_width, target_height), Image.Resampling.LANCZOS)
    return image

def create_zoom_frames(image, zoom_steps=8):
    """Create zoom-in animation frames."""
    frames = []
    width, height = image.size
    
    # Start with full image, zoom into center
    for step in range(zoom_steps):
        zoom_factor = 1 + (step / zoom_steps) * 0.5  # Zoom from 1x to 1.5x
        
        # Calculate crop box to simulate zoom
        crop_width = int(width / zoom_factor)
        crop_height = int(height / zoom_factor)
        left = (width - crop_width) // 2
        top = (height - crop_height) // 2
        
        crop_box = (left, top, left + crop_width, top + crop_height)
        zoomed = crop_and_resize(image, crop_box, 1200, 900)
        frames.append(zoomed)
    
    return frames

def create_zoom_and_pan_frames(image, pan_steps=15, direction='right'):
    """Create combined zoom + pan animation frames.
    Starts at random zoom level and pans in one direction while zooming out.
    """
    frames = []
    width, height = image.size
    
    # Random starting zoom (between 1.5x and 3.0x)
    start_zoom = random.uniform(1.5, 3.0)
    end_zoom = random.uniform(1.3,1.0)#1.0  # Zoom out to full image
    
    # Random starting position
    start_x = random.randint(0, int(width * 0.3))
    start_y = random.randint(0, int(height * 0.3))
    
    for step in range(pan_steps):
        # Current zoom level (from start to end)
        current_zoom = start_zoom + (end_zoom - start_zoom) * (step / pan_steps)
        
        # Current pan position
        if direction == 'right':
            current_x = start_x + int((step / pan_steps) * (width * 0.3))
            current_y = start_y
        elif direction == 'left':
            current_x = start_x - int((step / pan_steps) * (width * 0.3))
            current_y = start_y
        elif direction == 'down':
            current_x = start_x
            current_y = start_y + int((step / pan_steps) * (height * 0.3))
        else:  # up
            current_x = start_x
            current_y = start_y - int((step / pan_steps) * (height * 0.3))
        
        # Calculate crop box based on zoom and position
        crop_width = int(width / current_zoom)
        crop_height = int(height / current_zoom)
        
        # Clamp to image bounds
        left = max(0, min(current_x, width - crop_width))
        top = max(0, min(current_y, height - crop_height))
        
        crop_box = (left, top, left + crop_width, top + crop_height)
        frame = crop_and_resize(image, crop_box, 1200, 900)
        frames.append(frame)
    
    return frames

def create_pan_frames(image, pan_steps=10, direction='right'):
    """Create panning animation frames."""
    frames = []
    width, height = image.size
    
    for step in range(pan_steps):
        # Calculate pan offset (percentage of image width)
        offset = int((step / pan_steps) * (width * 0.2))
        
        if direction == 'right':
            left = offset
            top = 0
        elif direction == 'left':
            left = width - offset
            top = 0
        elif direction == 'down':
            left = 0
            top = offset
        else:  # up
            left = 0
            top = height - offset
        
        crop_box = (left, top, left + int(width * 0.8), top + int(height * 0.8))
        panned = crop_and_resize(image, crop_box, 1200, 900)
        frames.append(panned)
    
    return frames

def create_animation_sequence(images):
    """Create full animation sequence from images."""
    all_frames = []
    
    # Pan directions to alternate
    directions = ['right', 'left', 'down', 'up']
    
    for img_idx, image in enumerate(images):
        print(f"\n  Processing image {img_idx + 1}/{len(images)}")
        
        # Random direction and duration
        direction = random.choice(directions)
        duration = random.randint(60, 80)  # More frames = smoother, slower animation
        
        print(f"    - Creating combined zoom+pan ({direction})...")
        frames = create_zoom_and_pan_frames(image, pan_steps=duration, direction=direction)
        all_frames.extend(frames)
    
    print(f"\n✓ Total frames created: {len(all_frames)}")
    return all_frames

def generate_gif(frames, output_path, duration=100):
    """Generate GIF from frames."""
    if not frames:
        print("✗ No frames to generate GIF")
        return
    
    # Create output directory if needed
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    # Save as GIF
    frames[0].save(
        output_path,
        save_all=True,
        append_images=frames[1:],
        duration=duration,
        loop=0,  # Loop infinitely
        optimize=False
    )
    
    file_size = os.path.getsize(output_path) / 1024 / 1024
    print(f"\n✅ GIF generated: {output_path}")
    print(f"   Size: {file_size:.2f} MB")
    print(f"   Frames: {len(frames)}")
    print(f"   Duration: ~{len(frames) * duration / 1000:.1f} seconds")

def main():
    print("🎬 Lernatlas Animation Generator\n")
    
    # Check if folder exists
    if not os.path.exists(PDF_FOLDER):
        print(f"✗ Folder '{PDF_FOLDER}' not found!")
        print(f"   Please create the folder and add PDFs there.")
        return
    
    # Load PDFs
    pdf_files = load_pdfs(PDF_FOLDER)
    if not pdf_files:
        print("✗ No PDFs found in folder!")
        return
    
    # Convert PDFs to images
    print("\n📄 Converting PDFs to images...")
    all_images = []
    for pdf_file in pdf_files:  # Limit to first 3 PDFs for demo
        images = pdf_to_images(pdf_file, dpi=120)
        if images:
            # Use first page of each PDF
            all_images.append(images[0])
    
    if not all_images:
        print("✗ Failed to load images from PDFs!")
        return
    
    # Create animation sequence
    print(f"\n🎨 Creating animation sequence ({len(all_images)} images)...")
    frames = create_animation_sequence(all_images)
    
    # Generate GIF
    print(f"\n💾 Generating GIF...")
    generate_gif(frames, OUTPUT_GIF, duration=FRAME_DURATION)

if __name__ == '__main__':
    main()
