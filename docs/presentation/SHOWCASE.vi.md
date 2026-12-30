<p align="center"><img src="images/banner-vi.png" alt="HiTechCloud Homebrew Tap"></p>

# Showcase: HiTechCloud Homebrew Tap

[English](SHOWCASE.md) · **Tiếng Việt** · [Về README](../../README.vi.md)

Cài HiTechCloud Mail và HiTechCloud CLI, mỗi thứ một lệnh brew.

Tải về: [PowerPoint](homebrew-tap-vi.pptx) · [PDF](homebrew-tap-vi.pdf)

Bản đầy đủ: [PowerPoint](homebrew-tap-day-du-vi.pptx) · [PDF](homebrew-tap-day-du-vi.pdf) · [Catalog](homebrew-tap-catalog-vi.pdf) · [Sổ tay kỹ thuật](homebrew-tap-so-tay-ky-thuat-vi.pdf) · [Tài liệu tiếng Việt](../vi/README.md)

## Vì sao nên cài qua Homebrew

| Trước đây | Với dự án này |
| --- | --- |
| Phải tự tìm đúng tệp cài cho máy Mac của mình | Một lệnh tự chọn bản chip Apple hoặc Intel |
| Bản ứng dụng thư này không tự cập nhật | brew upgrade cài bản mới nhất |
| Kiểm tra tệp tải về bằng tay rất hay bị bỏ qua | Homebrew dừng lại nếu SHA-256 không khớp |

## Trong tap có gì

<img src="images/features-vi.png" alt="hitechcloud-mail; hitechcloud-cli; Mã băm; Gỡ sạch">

## Từ bản phát hành tới máy của bạn

<img src="images/flow-vi.png" alt="Phát hành → Cập nhật → Kiểm tra → Cài đặt">

## Kho gồm những gì

| Thành phần | Nhiệm vụ |
| --- | --- |
| Casks/hitechcloud-mail.rb | Ứng dụng trên Mac |
| Formula/hitechcloud-cli.rb | Công cụ dòng lệnh |
| cask_renames.json | Chuyển người dùng tên cask cũ sang tên mới |
| tools/rebrand/ | Script áp các thay đổi của HiTechCloud lên bản gốc |
| NOTICE, CHANGES-HITECHCLOUD.md | Nguồn gốc của cask và danh sách thay đổi |

## Cài ứng dụng thư

1. Cài Homebrew nếu máy chưa có
2. Chạy lệnh cask
3. Mở ứng dụng một lần, rồi chọn Open Anyway trong System Settings › Privacy & Security (macOS 12 đến 14: nhấp chuột phải, chọn Open)

```bash
# HiTechCloud Mail for Mac
brew install --cask hitechcloudvn/tap/hitechcloud-mail

# HiTechCloud command line client, macOS and Linux
brew install hitechcloudvn/tap/hitechcloud-cli

# later
brew upgrade
```

## Trước lần mở đầu tiên

- **Chưa được Apple công chứng.** Ứng dụng ký ad hoc nên macOS cảnh báo ở lần mở đầu
- **Gỡ cài đặt vẫn giữ dữ liệu.** Dùng --zap để xoá cả kho thư và thiết lập trên máy
- **Không có bản thử nghiệm.** Tap chỉ theo các bản phát hành chính thức

## Xem trước bài giới thiệu

[<img src="images/deck-vi.png" alt="Xem trước bài giới thiệu">](homebrew-tap-vi.pdf)
