# FUTURES SIGNAL 1.3 – GitHub Pages PWA

Bản phát hành giao diện thống nhất cho Windows, iPhone và iPad, kế thừa watchlist/lưu trữ cục bộ từ nhánh 1.2.

## Điểm mới
- Bảng giá phong cách VNDirect với header ghi tối, chữ trắng.
- Màu tăng xanh, giảm đỏ, đứng giá ghi; màu cam chỉ dùng làm điểm nhấn.
- Responsive desktop/tablet/mobile.
- Service worker cache `futures-signal-v13` để thiết bị nhận bản cập nhật.
- Giữ mã nguồn backend Windows trong gói để thử nghiệm cục bộ; GitHub Pages chỉ host file tĩnh.

## Triển khai GitHub Pages
Upload toàn bộ nội dung trong thư mục này vào repo `ktschuhai/futures-signal` (không upload file `.env`, không tạo repo mới), sau đó Commit changes. Mở PWA và refresh để nhận bản mới.

## Giới hạn kết nối DNSE – đọc trước
GitHub Pages không chạy Python/FastAPI. Vì vậy bản PWA trên GitHub **chưa tự kết nối DNSE Production**. Backend `server.py` chỉ chạy cục bộ trên Windows và cần được kiểm thử với tài khoản/SDK DNSE thật. Không đưa API Secret vào GitHub hoặc trình duyệt. iPhone/iPad chưa có backend riêng hoặc relay an toàn; không được hiểu cập nhật GitHub là tự có dữ liệu realtime trên mọi thiết bị.

Trạng thái dữ liệu chỉ được coi là live khi backend nhận bản tin thực từ DNSE. Dữ liệu snapshot/thử nghiệm không phải giá realtime.
