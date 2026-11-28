# FUTURES SIGNAL 0.7

## Nâng cấp watchlist
- Tìm kiếm nhanh trong danh mục theo mã.
- Chọn từng mã hoặc chọn tất cả.
- Bỏ chọn và xóa nhiều mã cùng lúc.
- Xóa một mã trực tiếp trên từng dòng.
- Danh mục vẫn lưu riêng trên từng thiết bị trong localStorage.
- Lịch sử snapshot đã lưu không bị xóa khi bỏ mã khỏi watchlist.
- Giữ lại các chức năng dòng tiền, cảnh báo và phân tích kỹ thuật của 0.6.

## Dữ liệu thị trường và FireAnt
Bản 0.7 này **chưa bật kết nối dữ liệu thị trường tự động từ FireAnt**. Tài liệu API công khai FireAnt mô tả OAuth2, nhưng không đủ căn cứ trong bản triển khai này để xác nhận quyền tài khoản FREE đối với feed giá realtime, dữ liệu phái sinh, nến intraday và Order Flow. Không nhúng mật khẩu/token vào frontend và không dùng endpoint không được xác nhận.
Bước tích hợp FireAnt cần xác minh chính thức các endpoint, scope, quyền gói FREE, CORS, giới hạn gọi và điều khoản sử dụng. App không giả lập dữ liệu thật.

## Cài đặt
Xem `HUONG_DAN_CAI_DAT.md`. Bản PWA được host tĩnh trên HTTPS. Để cập nhật trên GitHub Pages, upload các file bản mới vào repository hiện tại và commit; không cần tạo repository mới.

## Lưu ý
- Mỗi thiết bị lưu danh mục riêng; không tự đồng bộ watchlist giữa iPhone và máy tính.
- Tín hiệu là heuristic, không phải xác suất sinh lời đã kiểm định.
