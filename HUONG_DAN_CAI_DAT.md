# HƯỚNG DẪN FUTURES SIGNAL 1.3

## A. Cập nhật GitHub Pages
1. Tải ZIP và giải nén.
2. Mở thư mục `FuturesSignal_1.3`.
3. Upload toàn bộ nội dung bên trong lên repo cũ `ktschuhai/futures-signal`.
4. Không upload `.env`; không tạo repo mới.
5. Commit changes. Trên Windows nhấn Ctrl+F5; trên iPhone/iPad mở lại PWA sau khi có mạng để Service Worker nhận cache v13.

## B. Bảo mật
- Không đưa API Key/Secret Production vào GitHub, HTML, JavaScript hoặc ảnh chụp.
- File `.env` chỉ tạo trên máy tính cục bộ từ `.env.example`; `.gitignore` đã loại `.env`.

## C. Kết nối DNSE
GitHub Pages chỉ phục vụ PWA tĩnh, không chạy `server.py`. Backend Windows trong gói là nhánh chạy thử riêng; cần cài SDK DNSE và xác minh thực tế trước khi coi là live. PWA GitHub hiện chưa có cầu nối an toàn tới backend và chưa cấp dữ liệu realtime độc lập cho iPhone/iPad.
