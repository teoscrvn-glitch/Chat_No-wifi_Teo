# Téo Studio — thay đổi trong bản tùy biến

## Đã chỉnh sửa

- Việt hóa 1.214 chuỗi giao diện Android trong tài nguyên mặc định và `values-vi`, bao gồm 7 nhóm chuỗi số nhiều.
- Việt hóa các nhãn và mô tả hiển thị trực tiếp trong layout cuộc gọi, phát trực tiếp, cài đặt video, nhắn tin và màn hình quyền.
- Đổi tên ứng dụng hiển thị thành **Téo Studio**.
- Đồng bộ biểu tượng launcher, biểu tượng thông báo, ảnh nhận diện 1024 px, icon cửa hàng 512 px và trình tạo icon.
- Loại bỏ ảnh chụp màn hình cửa hàng cũ còn thương hiệu MeshLive; chưa thay bằng ảnh chụp giả.
- Đổi tên dự án Gradle thành `TeoStudio`.
- Sửa workflow Android dùng `android-actions/setup-android@v4` để tránh yêu cầu gói SDK `tools` đã bị ngừng cung cấp.
- Sửa workflow CodeQL: Java/Kotlin dùng `manual` và build Android trước khi phân tích; Python tiếp tục dùng `none`.
- Thêm `SECURITY_AUDIT_TEO_STUDIO.md` ghi lại phạm vi rà soát bảo mật tĩnh.

## Cố ý giữ nguyên

- `applicationId` vẫn là `io.github.meshlive.app` để Android có thể nhận diện bản này là bản cập nhật của APK đã cài. Đổi ID sẽ khiến Android coi nó là ứng dụng khác.
- Gói mã nguồn và giấy phép GPL-3.0-or-later, thông báo bản quyền và các giấy phép thư viện bên thứ ba được giữ lại.
- Địa chỉ email hỗ trợ gốc được giữ nguyên, không tự tạo địa chỉ hỗ trợ giả.
- Các ID giao thức, tên codec, thuật ngữ kỹ thuật (Bluetooth, Wi-Fi, JPEG, AV1, VP9, H.264, HEVC) được giữ nguyên khi cần thiết.

## Kiểm tra đã thực hiện

- Đã phân tích cú pháp 165 tệp XML Android: không có lỗi XML.
- Đã kiểm tra cú pháp Python của trình tạo icon.
- Đã kiểm tra cú pháp YAML của hai workflow GitHub Actions.
- Đã tìm kiếm các mẫu thực thi lệnh, tải DEX động, `eval`, quyền SMS, accessibility service, device admin, overlay và JavaScript bridge: không phát hiện các mẫu đó.
- Có hai vị trí reflection chỉ đọc `android.os.SystemProperties` để lấy thông tin thiết bị/hệ thống.
- Có các quyền camera, micrô, Bluetooth, Wi-Fi, Internet và foreground service phục vụ tính năng tương ứng.

## Giới hạn cần biết

Chưa thể build APK trong môi trường đóng gói này vì không có Android SDK và các thư viện native cần tải từ nguồn upstream. GitHub Actions sẽ tải các nguồn native đã ghim commit/hash, sau đó build APK. Báo cáo bảo mật là rà soát tĩnh, không thay thế kiểm thử động hoặc phân tích APK đã cài.
