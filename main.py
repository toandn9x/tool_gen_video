import argparse
import os
from dotenv import load_dotenv
from modules import title_generator, script_generator, image_generator, voiceover_generator, video_editor, thumbnail_generator

# Load environment variables
load_dotenv()

def main():
    parser = argparse.ArgumentParser(description="AI Stickman Video Generator")
    parser.add_argument("--mock", action="store_true", help="Run in mock mode (no API definitions needed)")
    parser.add_argument("--topic", type=str, help="Topic for the video")
    parser.add_argument("--auto-select", action="store_true", help="Automatically select the first title")
    
    args = parser.parse_args()

    # 0. Cleanup old files
    print("[*] Cleaning up old files...")
    for file in os.listdir():
        try:
            if file.startswith("image_") and file.endswith(".png"):
                os.remove(file)
            elif file.startswith("audio_") and file.endswith(".mp3"):
                os.remove(file)
            elif file == "output_video.mp4":
                os.remove(file)
            elif file == "thumbnail.png":
                os.remove(file)
        except PermissionError:
            print(f"Warning: Could not delete {file}. File is in use.")
        except Exception as e:
            print(f"Warning: Could not delete {file}: {e}")
    
    api_key = os.getenv("GOOGLE_API_KEY")
    if not args.mock and not api_key:
        print("\n[!] WARNING: GOOGLE_API_KEY not found. Switching to MOCK MODE automatically.")
        use_mock = True
    else:
        use_mock = args.mock
    
    # 1. Input Topic
    if args.topic:
        topic = args.topic
    else:
        print("--- AI STICKMAN VIDEO GENERATOR ---")
        topic = input("Nhập chủ đề video: ")

    # 2. Generate Titles
    print(f"\n[*] Đang tạo tiêu đề cho chủ đề: '{topic}'...")
    titles = title_generator.generate_titles(topic, use_mock=use_mock)
    
    print("\nTIMELINE VIRAL GỢI Ý:")
    for i, t in enumerate(titles):
        print(f"{i+1}. {t}")
    
    if len(titles) > 1:
        if args.auto_select:
             print("\n[Auto-Select] Choosing the first title.")
             idx = 0
        else:
            try:
                idx = int(input("\nChọn tiêu đề (1-5): ")) - 1
                if idx < 0 or idx >= len(titles):
                    print("Lựa chọn không hợp lệ, chọn tiêu đề đầu tiên.")
                    idx = 0
            except ValueError:
                 print("Lựa chọn không hợp lệ, chọn tiêu đề đầu tiên.")
                 idx = 0
    else:
        idx = 0
        
    selected_title = titles[idx]
    print(f"\n[*] Đã chọn: {selected_title}")

    # 3. Generate Script
    print("\n[*] Đang viết kịch bản...")
    script = script_generator.generate_script(selected_title, use_mock=use_mock)
    if not script or not script.get('scenes'):
        print("Error: Không thể tạo kịch bản.")
        return

    # 4. Generate Images
    print(f"\n[*] Đang tạo {len(script['scenes'])} hình ảnh...")
    images = image_generator.generate_images(script['scenes'], script['aspect_ratio'], use_mock=use_mock)

    # 5. Generate Voiceovers
    print("\n[*] Đang tạo giọng đọc...")
    audios = voiceover_generator.generate_voiceovers(script['scenes'], use_mock=use_mock)

    # 6. Create Video
    print("\n[*] Đang dựng video...")
    video_editor.create_video(images, audios, script['aspect_ratio'], script_data=script)

    # 7. Create Thumbnail
    print("\n[*] Đang tạo thumbnail...")
    thumbnail_generator.create_thumbnail(script['thumbnail_prompt'], script['aspect_ratio'], selected_title, use_mock=use_mock)

    print("\n✅ HOÀN TẤT! Video đã được lưu là 'output_video.mp4'")

if __name__ == "__main__":
    main()
