# Báo cáo rà soát bảo mật tĩnh — Téo Studio

Ngày rà soát: 30/11/2026  
Phạm vi: mã nguồn Android trong bản dự án đã chỉnh sửa. Đây là rà soát tĩnh, không phải kiểm thử động hoặc chứng nhận APK an toàn tuyệt đối.

## 1. Dấu hiệu mã độc thường gặp

Không tìm thấy trong mã nguồn ứng dụng:
- `Runtime.getRuntime().exec(...)` hoặc `ProcessBuilder(...)`.
- `DexClassLoader`, `PathClassLoader` hoặc `InMemoryDexClassLoader`.
- `eval(...)`.
- `BIND_ACCESSIBILITY_SERVICE` hoặc `BIND_DEVICE_ADMIN`.
- Quyền SMS (`READ_SMS`, `SEND_SMS`, `RECEIVE_SMS`).
- Quyền overlay `SYSTEM_ALERT_WINDOW`.
- `addJavascriptInterface(...)`.

Có hai vị trí dùng reflection (`Class.forName`) để đọc `android.os.SystemProperties` và lấy thông tin đặc tính hệ thống/giới hạn kết nối Bluetooth. Đây không phải cơ chế tải hoặc thực thi mã từ xa.

## 2. Quyền Android được khai báo

- Camera, microphone, chỉnh âm thanh và rung: cuộc gọi video/thoại, phát trực tiếp và thông báo.
- Bluetooth scan/connect/advertise và quyền vị trí trên Android cũ: tìm và kết nối thiết bị lân cận.
- Wi-Fi/network state, Wi-Fi Direct và Nearby Wi-Fi: các tính năng kết nối/chia sẻ tùy chọn.
- Internet: kiểm tra bản cập nhật GitHub và các chức năng mạng tùy chọn; cuộc gọi Bluetooth cơ bản không cần máy chủ.
- Foreground service, notification, wake lock, full-screen intent: duy trì cuộc gọi/phát trực tiếp và hiển thị cuộc gọi đến.
- `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`: đề nghị người dùng cho phép chạy nền ổn định.
- `RECEIVE_BOOT_COMPLETED`: hỗ trợ xử lý dịch vụ/khởi động theo cấu hình ứng dụng.

Quyền được khai báo không đồng nghĩa ứng dụng luôn sử dụng chúng; Android vẫn kiểm soát quyền runtime và người dùng có thể từ chối.

## 3. Mã native và thư viện bên thứ ba

Dự án có cầu nối native cho xử lý video/âm thanh. Script `tools/fetch_native_sources.py` tải các nguồn libaom, libvpx và libopus từ upstream và kiểm tra commit/hash đã ghim trước khi build. Các thư viện native không thể được kết luận sạch chỉ bằng tìm kiếm chuỗi trong Kotlin/Java; cần kiểm tra riêng mã native và APK đã đóng gói.

## 4. Giới hạn và khuyến nghị

Chưa chạy dynamic analysis, kiểm tra lưu lượng mạng thực tế, fuzzing, phân tích nhị phân thư viện native hoặc đối chiếu chứng thư ký APK. Vì vậy không thể kết luận “không có mã độc” một cách tuyệt đối.

Khuyến nghị:
1. Chỉ cài APK được tạo từ workflow/release của repository bạn kiểm soát.
2. Kiểm tra SHA-256 và chứng thư ký APK trước khi phát hành.
3. Chỉ cấp camera/micrô khi dùng cuộc gọi hoặc phát trực tiếp; tắt các thử nghiệm Wi-Fi/relay nếu không cần.
4. Không dùng bản Debug làm bản phát hành công khai.
