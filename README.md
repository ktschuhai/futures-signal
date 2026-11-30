# FUTURES SIGNAL 1.0

## Cập nhật giao diện
- Chuyển sang giao diện sáng lấy cảm hứng từ phong cách VNDirect: nền trắng, điểm nhấn cam, xanh tăng và đỏ giảm.
- Responsive cho desktop, tablet/iPad và điện thoại/iPhone; hỗ trợ xoay ngang/dọc.
- Bố cục bảng giá có cuộn ngang trên màn hình nhỏ thay vì làm vỡ trang.
- Giữ nguyên logic và localStorage của bản 0.9: watchlist, ticker autocomplete, cảnh báo và dữ liệu đã lưu trên từng thiết bị.
- Tăng phiên bản cache PWA để thiết bị nhận bản cập nhật mới.

## Trạng thái dữ liệu
Bản 1.0 này mới cập nhật giao diện và khả năng thích ứng màn hình. Chưa tích hợp connector DNSE Production và chưa xác minh dữ liệu realtime. Không nhập API Key/Secret vào frontend hoặc GitHub. Không có dữ liệu thật thì ứng dụng phải tiếp tục hiển thị trạng thái chưa kết nối; dữ liệu minh họa chỉ dùng khi người dùng chủ động chọn.

## Cài đặt / cập nhật
Tải ZIP, giải nén và tải **toàn bộ nội dung bên trong thư mục FuturesSignal_MVP** lên repository GitHub Pages hiện tại (ghi đè file cũ), sau đó Commit. Không tạo repository mới, không xóa dữ liệu trang web/localStorage. Trên máy tính nhấn Ctrl+F5; trên iPhone đóng PWA rồi mở lại sau khi service worker cập nhật.

## Kiến trúc thiết bị
PWA có thể cài riêng trên Windows, iPhone và iPad; localStorage của mỗi thiết bị độc lập. Backend chạy trên máy Windows chỉ phục vụ khi máy đang bật và không tự động cung cấp dữ liệu cho iPhone/iPad khi máy tắt. Phần kết nối Production đa thiết bị cần thiết kế backend/API an toàn riêng; bản này chưa triển khai phần đó.
