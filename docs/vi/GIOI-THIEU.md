# Giới thiệu HiTechCloud Homebrew Tap

Homebrew là chương trình quản lý phần mềm trên macOS và Linux, dùng bằng lệnh `brew`. Tap là một kho công thức cài đặt nằm ngoài danh sách chính của Homebrew. Tap này chứa công thức để cài HiTechCloud Mail trên Mac và công cụ dòng lệnh của HiTechCloud.

```sh
brew install --cask hitechcloudvn/tap/hitechcloud-mail
```

## Trong tap có gì

| Tên | Loại | Là gì | Phiên bản |
| --- | --- | --- | --- |
| `hitechcloud-mail` | Cask, công thức cài ứng dụng có giao diện | Ứng dụng thư trên Mac | 0.1.91-hitechcloud.4 |
| `hitechcloud-cli` | Formula, công thức cài công cụ dòng lệnh | Gọi API người dùng của HiTechCloud từ cửa sổ lệnh, trên macOS và Linux | 0.3.0 |

## Dành cho ai

- Người dùng Mac quen dùng Homebrew và muốn cài, cập nhật ứng dụng thư bằng lệnh.
- Người quản lý nhiều máy Mac, muốn ghi việc cài đặt vào kịch bản hoặc Brewfile.
- Người bảo trì, cần đưa bản mới của ứng dụng vào tap.

## Tính năng

- **Tự chọn tệp:** bản cho chip Apple hoặc Intel.
- **Kiểm mã băm:** tệp tải về không khớp SHA-256 thì Homebrew dừng lại.
- **Cập nhật bằng `brew upgrade`.** Ứng dụng không có bộ cập nhật riêng.
- **Gỡ theo hai mức:** giữ dữ liệu, hoặc xoá cả dữ liệu trên máy bằng `--zap`.
- **Nhận tên cũ:** ai đã cài tên cũ `hitechcloud-mail-desktop` được chuyển sang tên mới.

## Giới hạn

- Ứng dụng ký ad hoc, tức không gắn với Apple Developer ID, và chưa được Apple công chứng. macOS chặn ở lần mở đầu.
- Ứng dụng đang ở giai đoạn alpha, có thể còn chỗ chưa hoàn thiện.
- Cask chỉ dành cho Mac, từ macOS 12 Monterey.
- Tap chỉ giữ bản hiện tại. Bản cũ nằm ở [trang phát hành](https://github.com/hitechcloudvn/hitechcloud-mail-desktop/releases).
- Bản mới vào tap khi có người sửa cask, không tức thì cùng lúc với bản phát hành.

## Nguồn gốc và giấy phép

<!-- hitechcloud:keep -->
Tap dùng giấy phép MIT và sửa đổi từ [Nimbra tap](https://github.com/nimbra-mail/homebrew-tap). HiTechCloud Mail là bản sửa đổi của Nimbra desktop, dùng giấy phép GPL-3.0 trở lên. Cả hai dự án gốc do Luan Gjokaj và những người đóng góp phát triển. Các tác giả của Nimbra không làm ra, không bảo trợ và không hỗ trợ bản này.
<!-- /hitechcloud:keep -->

## Liên hệ

Lỗi của ứng dụng báo ở [kho hitechcloud-mail-desktop](https://github.com/hitechcloudvn/hitechcloud-mail-desktop/issues). Câu hỏi khác gửi tới <https://support.hitechcloud.vn>.
