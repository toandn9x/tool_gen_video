from moviepy import ImageClip, AudioFileClip, concatenate_videoclips, CompositeVideoClip, TextClip
from PIL import Image, ImageDraw, ImageFont
import numpy as np
import textwrap
import os

def create_text_image(text, width, height, position="bottom", fontsize=40, color="white", bg_color=None):
    """
    Creates a transparent image with text using Pillow, compatible with MoviePy.
    """
    img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    
    try:
        font = ImageFont.truetype("arial.ttf", fontsize)
    except:
        font = ImageFont.load_default()
        
    lines = textwrap.wrap(text, width=40) # Wrap text
    
    # Calculate text block size
    text_block_height = len(lines) * (fontsize + 10)
    
    # Determine Y position
    if position == "bottom":
        y = height - text_block_height - 50
    elif position == "top":
        y = 50
    else:
        y = (height - text_block_height) // 2
        
    for line in lines:
        # Draw text with outline
        # Center horizontally
        # Approximating width for centering since creating separate images is expensive
        # Just drawing blindly entered for now or use a heuristic
        # Better: use proper textbbox in new Pillow, but for compatibility:
        
        text_w = len(line) * (fontsize // 2) # Rough estimate
        x = (width - text_w) // 2
        
        # Outline (Black)
        outline_range = 2
        for off_x in range(-outline_range, outline_range+1):
            for off_y in range(-outline_range, outline_range+1):
                d.text((x+off_x, y+off_y), line, font=font, fill="black")
                
        # Main text
        d.text((x, y), line, font=font, fill=color)
        y += fontsize + 10
        
    return np.array(img)

def create_video(images, audios, aspect_ratio, script_data=None):
    clips = []
    
    if len(images) != len(audios):
        print(f"Error: Mismatch between images ({len(images)}) and audios ({len(audios)})")
        return

    # Determine resolution
    if aspect_ratio == "9:16":
        width, height = 720, 1280
    else:
        width, height = 1280, 720

    for idx, (img, aud) in enumerate(zip(images, audios)):
        if not os.path.exists(img) or not os.path.exists(aud):
            print(f"Missing file: {img} or {aud}")
            continue
            
        try:
            audio_clip = AudioFileClip(aud)
            duration = audio_clip.duration
            
            # Base Image Clip
            img_clip = ImageClip(img).with_duration(duration)
            
            # Subtitles Overlay
            overlays = [img_clip]
            
            if script_data and 'scenes' in script_data and idx < len(script_data['scenes']):
                scene = script_data['scenes'][idx]
                
                # Vietnamese Subtitle (Bottom)
                if 'voiceover_vi' in scene:
                    txt_vi_img = create_text_image(scene['voiceover_vi'], width, height, position="bottom", fontsize=30, color="yellow")
                    txt_vi_clip = ImageClip(txt_vi_img).with_duration(duration)
                    overlays.append(txt_vi_clip)
                    
                # English Subtitle (Top)
                if 'subtitle_en' in scene:
                    txt_en_img = create_text_image(scene['subtitle_en'], width, height, position="top", fontsize=24, color="white")
                    txt_en_clip = ImageClip(txt_en_img).with_duration(duration)
                    overlays.append(txt_en_clip)
            
            # Composite
            video_clip = CompositeVideoClip(overlays).with_audio(audio_clip)
            clips.append(video_clip)
            
        except Exception as e:
            print(f"Error creating clip for {img}: {e}")

    if clips:
        try:
            final_clip = concatenate_videoclips(clips, method="compose")
            final_clip.write_videofile("output_video.mp4", fps=24, codec="libx264", audio_codec="aac")
            print("Video saved as output_video.mp4")
        except Exception as e:
            print(f"Error rendering video: {e}")
    else:
        print("No clips created. Video generation failed.")
