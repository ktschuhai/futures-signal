# FUTURES SIGNAL 0.6

Ứng dụng web dùng chung trên Windows và iPhone, có thể cài như PWA (Progressive Web App).

## Có gì mới trong 0.6
- Bổ sung nút **Cài ứng dụng** và hướng dẫn cài riêng cho iPhone, Windows Chrome/Edge.
- Bổ sung manifest PWA đầy đủ, icon 180/192/512 px và Apple Touch Icon.
- Nâng cấp Service Worker: lưu bộ khung ứng dụng để mở lại khi mạng chập chờn; ưu tiên tải bản HTML mới khi có mạng.
- Giữ nguyên các module theo dõi snapshot, cảnh báo dòng tiền và phân tích kỹ thuật từ 0.5.
- Dùng chung một giao diện responsive cho desktop và mobile.

## Quan trọng về dữ liệu thị trường
Bản 0.6 **chưa tự động kết nối FireAnt/VNDirect hay nguồn dữ liệu thị trường khác**. Chưa có nguồn miễn phí nào được kiểm tra quyền truy cập, endpoint, schema và độ trễ thực tế trong bản này. Ứng dụng không tự tạo giá hoặc giả lập dữ liệu realtime. Các vùng dữ liệu thị trường sẽ vẫn báo chờ dữ liệu cho đến khi có feed hợp lệ.

Để đạt mục tiêu 0 đồng, bước tích hợp dữ liệu tiếp theo phải dùng nguồn được phép truy cập miễn phí, không vượt đăng nhập/giới hạn và phải hiển thị timestamp + độ trễ thực tế. Mục tiêu 1–2 phút chỉ có thể đạt nếu nhà cung cấp miễn phí đáp ứng; tốc độ Internet nhanh không tự làm nguồn dữ liệu cập nhật nhanh hơn.

## Chạy thử trên máy tính
1. Giải nén ZIP.
2. Mở thư mục `FuturesSignal_MVP`.
3. Nếu có Python 3, mở Terminal/CMD tại thư mục và chạy:
   ```bash
   python -m http.server 8080
   ```
4. Mở `http://localhost:8080`.

Cách này phù hợp để thử trên máy tính. Để cài PWA trên iPhone và dùng trên nhiều mạng, cần triển khai lên một địa chỉ HTTPS.

## Đưa lên mạng miễn phí bằng GitHub Pages
GitHub Pages có thể host bản web tĩnh miễn phí cho repository public:
1. Tạo tài khoản GitHub nếu chưa có.
2. Tạo repository mới, ví dụ `futures-signal`.
3. Upload toàn bộ **nội dung bên trong** thư mục `FuturesSignal_MVP` lên repository (để `index.html` nằm ở thư mục gốc).
4. Vào **Settings → Pages**.
5. Ở **Build and deployment**, chọn **Deploy from a branch**.
6. Chọn branch `main`, folder `/ (root)`, rồi Save.
7. Chờ GitHub Pages tạo URL HTTPS dạng `https://TEN-TAI-KHOAN.github.io/futures-signal/`.

Lưu ý: repository public nghĩa là mã nguồn ứng dụng được công khai. Không đưa mật khẩu, OTP, API key riêng tư hoặc thông tin tài khoản vào mã frontend. Nếu không muốn công khai mã nguồn, cần chọn dịch vụ/plan hosting phù hợp; không mặc định rằng mọi lựa chọn đều miễn phí.

## Cài trên iPhone
1. Mở URL HTTPS của GitHub Pages bằng **Safari**.
2. Bấm **Chia sẻ**.
3. Chọn **Thêm vào MH chính / Add to Home Screen**.
4. Nếu thấy tùy chọn **Open as Web App / Mở dưới dạng ứng dụng web**, bật tùy chọn đó.
5. Bấm **Thêm**.

Không cài PWA từ file ZIP hoặc `file://`. Cần URL HTTPS.

## Cài trên Windows
1. Mở cùng URL HTTPS bằng Chrome hoặc Edge.
2. Bấm biểu tượng cài đặt ở thanh địa chỉ (nếu hiện), hoặc menu trình duyệt → **Install FUTURES SIGNAL**.
3. Xác nhận cài đặt.

## Dữ liệu và đồng bộ
- Lịch sử, cấu hình và dữ liệu nhập tay lưu cục bộ trong trình duyệt của từng thiết bị.
- Máy tính và iPhone chạy độc lập; dữ liệu không tự đồng bộ qua thiết bị khác.
- Có thể dùng chức năng xuất/nhập JSON sẵn có để chuyển dữ liệu thủ công.
- Service Worker chỉ cache bộ khung ứng dụng, không cache endpoint API/luồng thị trường.

## Giới hạn khi chạy trên iPhone
- iOS có thể tạm dừng trang web khi app ở nền hoặc đóng. Cần mở app trong phiên giao dịch để cập nhật dữ liệu thường xuyên.
- Thông báo web phụ thuộc phiên bản iOS, quyền người dùng và trạng thái ứng dụng; không đảm bảo thông báo nền như app native.
- PWA không thay thế ứng dụng App Store.

## Cảnh báo phân tích
Điểm tổng hợp hiện là heuristic, chưa phải xác suất sinh lời đã được backtest. Không tự động đặt lệnh. Dữ liệu minh họa phải được nhận diện rõ là dữ liệu mẫu.
