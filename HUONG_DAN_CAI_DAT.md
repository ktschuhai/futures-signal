# Hướng dẫn đưa FUTURES SIGNAL 0.7 lên mạng miễn phí

## Chuẩn bị
- Cần tài khoản GitHub.
- Giải nén `FuturesSignal_0.6.zip`.
- Mở thư mục `FuturesSignal_0.6/FuturesSignal_MVP`.

## Upload
Tạo repository public tên `futures-signal`. Upload các file và thư mục con bên trong `FuturesSignal_MVP` trực tiếp vào thư mục gốc của repository. Không upload thư mục cha `FuturesSignal_0.6` như một tầng thừa.

Cấu trúc gốc trên GitHub cần có:
- `index.html`
- `manifest.webmanifest`
- `sw.js`
- `icons/`
- các file còn lại

## Bật GitHub Pages
Repository → Settings → Pages → Build and deployment:
- Source: Deploy from a branch
- Branch: `main`
- Folder: `/ (root)`
- Save

Sau khi GitHub Pages cấp URL HTTPS, mở URL đó bằng Safari trên iPhone để thêm vào màn hình chính. Trên Windows dùng Chrome/Edge để cài.

## Lưu ý
GitHub Pages miễn phí cho trang tĩnh theo điều kiện của GitHub; repository public làm mã nguồn hiển thị công khai. Không upload secret/token/mật khẩu. Bản này chưa có feed thị trường tự động; triển khai PWA không tự tạo quyền truy cập dữ liệu FireAnt/VNDirect.
