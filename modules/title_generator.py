import os
import google.generativeai as genai

def generate_titles(topic, use_mock=False):
    if use_mock:
        return [
            f"Sự thật về {topic} mà bạn chưa biết",
            f"Top 5 bí mật của {topic}",
            f"Tại sao {topic} lại quan trọng?",
            f"Hướng dẫn {topic} cho người mới bắt đầu",
            f"{topic}: Những điều lầm tưởng tai hại"
        ]

    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("Error: GOOGLE_API_KEY not found in .env")
        return [f"Tiêu đề Demo về {topic} (Thiếu API Key)"]

    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-flash-latest')

    prompt = f"""
Bạn là một chuyên gia chiến lược nội dung YouTube/TikTok. Hãy tạo 5 tiêu đề viral bằng tiếng Việt cho chủ đề: {topic}.
Tỷ lệ khung hình [9:16] or [16:9]
Số phút: 30s, 1 phút, 2 phút
Yêu cầu: Sử dụng 1 trong 3 công thức sau:
1. Biến đổi cực hạn: [Hành động] + [Đối tượng] + [Trạng thái: LẠNH LÙNG/BẤT KHẢ CHIẾN BẠI].
2. Sự thật phũ phàng: Tại sao bạn mãi [Thất bại] dù đã [Cố gắng]?
3. Lời cảnh tỉnh: [Hành động ngay] nếu không muốn [Hậu quả đáng sợ].
Viết hoa các từ khóa mạnh. Trả về danh sách tiêu đề (chỉ text, không số thứ tự đầu dòng).
"""
    try:
        response = model.generate_content(prompt)
        # Clean up response logic
        titles = [line.strip().lstrip('12345.-* ') for line in response.text.split('\n') if line.strip()]
        return titles[:5]
    except Exception as e:
        print(f"Error calling Google Gemini: {e}")
        return [f"Tiêu đề Demo về {topic} (Lỗi API)"]
