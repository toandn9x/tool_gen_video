import requests
from PIL import Image, ImageDraw, ImageFont
import os
import textwrap

def create_thumbnail(prompt, aspect_ratio, title_text, use_mock=False):
    width, height = (720, 1280) if aspect_ratio == "9:16" else (1280, 720)
    
    # 1. Download Background Image from Pollinations
    print(f"[*] Downloading thumbnail background: {prompt[:30]}...")
    
    # Construct "Better Than Yesterday" style prompt for thumbnail too
    final_prompt = (
        f"Create a clean, minimalist digital illustration in the style of 'Better Than Yesterday' YouTube channel. "
        f"Subject: A classic STICK FIGURE (người que) representing: {prompt}. "
        f"Text: Write 'VIDEO' clearly in background. "
        f"Style: Classic stickman with a perfect circle head, expressive face, "
        f"smooth black lines, NO shading, thick lines. Background: Solid beige color (#FDF6E3). "
        f"Aspect Ratio: {aspect_ratio}. High contrast. Center composition."
    )
    
    prompt_encoded = requests.utils.quote(final_prompt)
    image_url = f"https://image.pollinations.ai/prompt/{prompt_encoded}?width={width}&height={height}&nologo=true"
    
    try:
        response = requests.get(image_url)
        if response.status_code == 200:
            with open("thumbnail.png", "wb") as f:
                f.write(response.content)
        else:
            print(f"Thumbnail download failed: {response.status_code}. Creating blank.")
            Image.new('RGB', (width, height), color = (253, 246, 227)).save("thumbnail.png")
            
    except Exception as e:
        print(f"Error downloading thumbnail: {e}")
        Image.new('RGB', (width, height), color = (253, 246, 227)).save("thumbnail.png")

    # 2. Overlay Title Text
    try:
        img = Image.open("thumbnail.png")
        d = ImageDraw.Draw(img)
        
        # Load default font
        try:
            # Try to load Arial (Windows common) or default
            font = ImageFont.truetype("arial.ttf", 60)
        except:
            font = ImageFont.load_default()
            
        # Wrap text
        lines = textwrap.wrap(title_text.upper(), width=20)
        
        # Calculate text height
        # Simple estimation if font.getbbox not available in old PIL
        text_height = 0
        for line in lines:
             text_height += 80 # approx line height
             
        y_text = height // 3
        for line in lines:
            # Center text
            # bbox = d.textbbox((0, 0), line, font=font) # New PIL
            # w = bbox[2] - bbox[0]
            # Old PIL fallback:
            w = len(line) * 30 # Rough estimate for centering
            
            # Draw text with outline for visibility
            d.text(((width - w) / 2 - 2, y_text - 2), line, font=font, fill="white")
            d.text(((width - w) / 2 + 2, y_text - 2), line, font=font, fill="white")
            d.text(((width - w) / 2 - 2, y_text + 2), line, font=font, fill="white")
            d.text(((width - w) / 2 + 2, y_text + 2), line, font=font, fill="white")
            
            d.text(((width - w) / 2, y_text), line, font=font, fill="red")
            y_text += 80
            
        img.save("thumbnail.png")
        print("Thumbnail saved as thumbnail.png")
        
    except Exception as e:
        print(f"Error overlaying text on thumbnail: {e}")
