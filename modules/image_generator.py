import requests
import os
from PIL import Image, ImageDraw, ImageFont
import textwrap

def generate_images(scenes, aspect_ratio, use_mock=False):
    images = []
    
    # Define size based on aspect ratio
    if aspect_ratio == "9:16":
        width, height = 720, 1280
    else:
        width, height = 1280, 720
        
    for index, scene in enumerate(scenes):
        image_path = f"image_{index}.png"
        
        if use_mock:
            # Generate placeholder image with Pillow
            img = Image.new('RGB', (width, height), color = (253, 246, 227)) # Beige background
            d = ImageDraw.Draw(img)
            
            # Draw stickman (simplified as lines and circle)
            # Head
            center_x, center_y = width // 2, height // 2
            head_radius = 50
            d.ellipse([center_x - head_radius, center_y - 150 - head_radius, 
                       center_x + head_radius, center_y - 150 + head_radius], outline="black", width=5)
            # Body
            d.line([(center_x, center_y - 100), (center_x, center_y + 100)], fill="black", width=5)
            # Arms
            d.line([(center_x, center_y - 80), (center_x - 60, center_y)], fill="black", width=5)
            d.line([(center_x, center_y - 80), (center_x + 60, center_y)], fill="black", width=5)
            # Legs
            d.line([(center_x, center_y + 100), (center_x - 50, center_y + 200)], fill="black", width=5)
            d.line([(center_x, center_y + 100), (center_x + 50, center_y + 200)], fill="black", width=5)
            
            # Draw Keyword
            try:
                # Use default font since we can't guarantee a font file exists
                font = ImageFont.load_default()
                # Scale up text effect (fake bold/size by drawing multiple times is hard with default font)
                # Just draw text simply
                text = scene.get('keyword', '').upper()
                d.text((center_x - len(text)*3, center_y - 250), text, fill="black")
                
                # Draw Prompt description locally to know what it is
                desc = textwrap.fill(scene.get('image_prompt', ''), width=40)
                d.text((10, height - 100), desc, fill="black")
                
            except Exception as e:
                print(f"Font error: {e}")
                
            img.save(image_path)
            images.append(image_path)
            
        else:
            # Real API Call (Pollinations.ai - Free)
            # Construct "Better Than Yesterday" style prompt
            description = scene.get('image_prompt', '')
            keyword = scene.get('keyword', '')
            
            final_prompt = (
                f"Create a clean, minimalist digital illustration in the style of 'Better Than Yesterday' YouTube channel. "
                f"Subject: A classic STICK FIGURE (người que) representing: {description}. "
                f"Text: Write '{keyword}' clearly in the image in bold black handwritten font. "
                f"Style: Classic stickman with a perfect circle head, expressive face (matching the mood), "
                f"smooth black lines, NO shading. Background: Solid beige color (#FDF6E3). "
                f"Aspect Ratio: {aspect_ratio}. High contrast."
            )
            
            prompt_encoded = requests.utils.quote(final_prompt)
            image_url = f"https://image.pollinations.ai/prompt/{prompt_encoded}?width={width}&height={height}&nologo=true"
            
            print(f"[*] Downloading image for: {scene.get('keyword', 'scene')}...")
            try:
                response = requests.get(image_url)
                if response.status_code == 200:
                    with open(image_path, 'wb') as f:
                        f.write(response.content)
                    images.append(image_path)
                else:
                    print(f"Pollinations Error: {response.status_code}")
                    # Fallback to mock logic if download fails, to capture at least something? 
                    # Or just fail gracefully. Let's create a blank fallback.
                    with open(image_path, 'wb') as f: f.write(b'\0')
                    images.append(image_path)
            except Exception as e:
                print(f"Error downloading image: {e}")
                images.append(image_path)

    return images
