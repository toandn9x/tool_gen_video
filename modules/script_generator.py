import os
import google.generativeai as genai
import json
import re

def generate_script(title, use_mock=False):
    if use_mock:
        return {
            'scenes': [
                {'keyword': 'VẤN ĐỀ', 'voiceover_vi': f'Bạn có biết {title} là một vấn đề lớn?', 'subtitle_en': 'Do you know this is a big problem?', 'image_prompt': 'Stickman confused scratching head'},
                {'keyword': 'NGUYÊN NHÂN', 'voiceover_vi': 'Nguyên nhân chính là do chúng ta chưa hiểu rõ về nó.', 'subtitle_en': 'The main reason is lack of understanding.', 'image_prompt': 'Stickman reading a book studying'},
                {'keyword': 'GIẢI PHÁP', 'voiceover_vi': 'Hãy bắt đầu tìm hiểu ngay hôm nay để thay đổi.', 'subtitle_en': 'Start learning today to change.', 'image_prompt': 'Stickman having an idea lightbulb'},
                {'keyword': 'THÀNH CÔNG', 'voiceover_vi': 'Và bạn sẽ đạt được kết quả không ngờ.', 'subtitle_en': 'And you will get unexpected results.', 'image_prompt': 'Stickman super happy victory pose'},
            ],
            'aspect_ratio': '9:16',
            'thumbnail_prompt': f'A minimalistic illustration of {title}, stickman style, high contrast'
        }

    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("Error: GOOGLE_API_KEY not found")
        return None

    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-flash-latest')

    prompt = f"""
Đóng vai bậc thầy kể chuyện viral. Viết kịch bản video ngắn cho tiêu đề: {title}.
Quy tắc quan trọng:
1. Tốc độ: Tuỳ thuộc số phút video (60 giây). Mỗi cảnh chỉ dài 1.5 - 2 giây.
2. Giọng văn: Bình dân, dễ hiểu cho mọi lứa tuổi (từ 10-80 tuổi), như một người bạn thông thái đang kể chuyện. Tránh dùng từ chuyên môn phức tạp.
3. Cấu trúc Hook: 3 cảnh đầu tiên (6 giây đầu) phải là một 'Combo' cực mạnh: Cảnh 1 đặt câu hỏi/nêu vấn đề -> Cảnh 2 tạo cú twist/nghịch lý -> Cảnh 3 dẫn dắt vào giải pháp.
4. Số phút: 30s, 1 phút, 2 phút
5. Định dạng đầu ra JSON strict (không markdown, không giải thích thêm):
{{
  "scenes": [
    {{
      "keyword": "TỪ KHOÁ (max 3 từ)",
      "voiceover_vi": "Lời thoại tiếng Việt...",
      "subtitle_en": "English translation (short)...",
      "image_prompt": "Mô tả hình ảnh (English, detailed, Style: Funny minimalist stickman drawing, black ink on white background, handwritten style, meme aesthetic)..."
    }}
  ],
  "aspect_ratio": "9:16",
  "thumbnail_prompt": "Mô tả thumbnail (English)"
}}
"""
    try:
        response = model.generate_content(prompt)
        text = response.text
        
        # Clean markdown code blocks if present
        if "```json" in text:
            text = text.split("```json")[1].split("```")[0].strip()
        elif "```" in text:
            text = text.split("```")[1].strip()
            
        script_data = json.loads(text)
        return script_data

    except Exception as e:
        print(f"Error converting script: {e}")
        return None
