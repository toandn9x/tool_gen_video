# AI Stickman Video Generator

## Mô tả
Tool tự động tạo video người que viral cho YouTube, TikTok, Reels dựa trên quy trình AI:
- Sinh tiêu đề viral
- Viết kịch bản phân cảnh
- Sinh prompt AI tạo ảnh
- Tạo voiceover
- Lắp ghép thành video hoàn chỉnh
- Tạo thumbnail

## Cài đặt
```bash
pip install -r requirements.txt
```

## Sử dụng
```bash
python main.py
```

## Cấu trúc thư mục
- main.py
- modules/
  - title_generator.py
  - script_generator.py
  - image_generator.py
  - voiceover_generator.py
  - video_editor.py
  - thumbnail_generator.py
- requirements.txt

## Lưu ý
- Cần điền API key cho OpenAI, Stable Diffusion/DALL-E, ElevenLabs/Vbee nếu dùng dịch vụ thật.
- Các module mẫu đang dùng placeholder, cần tích hợp API thực tế để chạy end-to-end.

python main.py --topic "Chủ đề bạn muốn" --auto-select