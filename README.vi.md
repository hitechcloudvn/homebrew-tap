<p align="center"><img src="docs/presentation/images/banner-vi.png" alt="HiTechCloud Homebrew Tap: Cài HiTechCloud Mail và HiTechCloud CLI, mỗi thứ một lệnh brew"></p>

# HiTechCloud Homebrew Tap

[English](README.md) · **Tiếng Việt**

Homebrew tap của HiTechCloud. Kho có cask cho [HiTechCloud Mail trên Mac](https://github.com/hitechcloudvn/hitechcloud-mail-desktop) và formula cho công cụ dòng lệnh HiTechCloud. Homebrew tải tệp từ bản phát hành trên GitHub rồi đối chiếu với mã băm lưu ở đây.

**Showcase**: [tính năng, luồng xử lý, thành phần](docs/presentation/SHOWCASE.vi.md) · **Bài giới thiệu**: [PowerPoint](docs/presentation/homebrew-tap-vi.pptx), [PDF](docs/presentation/homebrew-tap-vi.pdf)

<p align="center"><img src="docs/presentation/images/features-vi.png" alt="Trong tap có gì: hitechcloud-mail; hitechcloud-cli; Mã băm; Gỡ sạch"></p>

## Cách hoạt động

<p align="center"><img src="docs/presentation/images/flow-vi.png" alt="Phát hành → Cập nhật → Kiểm tra → Cài đặt"></p>

## Cài đặt

```sh
brew install --cask hitechcloudvn/tap/hitechcloud-mail
```

Homebrew thêm tap, tải ứng dụng từ [trang phát hành](https://github.com/hitechcloudvn/hitechcloud-mail-desktop/releases/latest), kiểm tra mã băm rồi đặt `HiTechCloudMail.app` vào thư mục Applications.

Cần macOS 12 Monterey trở lên, chip Apple hoặc Intel.

Ứng dụng do HiTechCloud ký ad hoc, không có Apple Developer ID và chưa được Apple công chứng. Lần đầu mở, hãy nhấp chuột phải vào ứng dụng rồi chọn **Open**. Cách khác là cài với tuỳ chọn `--no-quarantine` của Homebrew, hoặc chạy lệnh sau khi cài:

```sh
xattr -dr com.apple.quarantine /Applications/HiTechCloudMail.app
```

## Cập nhật

Bản HiTechCloud Mail này không tự cập nhật, việc cập nhật do Homebrew thực hiện:

```sh
brew upgrade --cask hitechcloud-mail
```

## Gỡ cài đặt

```sh
brew uninstall --cask hitechcloud-mail
```

Lệnh trên gỡ ứng dụng nhưng giữ lại thiết lập và thư đã lưu trên máy. Muốn xoá cả phần đó:

```sh
brew uninstall --zap --cask hitechcloud-mail
```

Lệnh này xoá `~/Library/Application Support/HiTechCloud Mail` (kho thư đã mã hoá và thiết lập), `~/Library/Caches/HiTechCloud Mail` và tuỳ chọn của ứng dụng. Thư của bạn vẫn ở nhà cung cấp. Phiên đăng nhập trong Keychain không bị đụng tới; muốn xoá, hãy gỡ trong Keychain Access.

## Cask được cập nhật thế nào

[`Casks/hitechcloud-mail.rb`](Casks/hitechcloud-mail.rb) trỏ tới tệp cài của một [bản phát hành desktop](https://github.com/hitechcloudvn/hitechcloud-mail-desktop/releases) kèm SHA-256. Mỗi lần ứng dụng phát hành, phiên bản và mã băm ở đây được cập nhật theo. Các bản pre-release không được đưa vào.

Câu hỏi hoặc lỗi: mở issue tại [hitechcloudvn/hitechcloud-mail-desktop](https://github.com/hitechcloudvn/hitechcloud-mail-desktop/issues), hoặc liên hệ [HiTechCloud Support](https://support.hitechcloud.vn).

## HiTechCloud CLI

Tap còn có công cụ dòng lệnh của HiTechCloud ([`Formula/hitechcloud-cli.rb`](Formula/hitechcloud-cli.rb)), chạy trên macOS và Linux:

```sh
brew install hitechcloudvn/tap/hitechcloud-cli
```

## Giấy phép

[![License: MIT](https://img.shields.io/badge/license-MIT-3da639?style=flat)](LICENSE)
[![HiTechCloud Support](https://img.shields.io/badge/support-HiTechCloud-0b6fb8?style=flat)](https://support.hitechcloud.vn)

<!-- hitechcloud:keep -->
MIT (xem [LICENSE](LICENSE)). Cask HiTechCloud Mail là bản sửa đổi từ Nimbra tap
(https://github.com/nimbra-mail/homebrew-tap); xem [NOTICE](NOTICE) và [CHANGES-HITECHCLOUD.md](CHANGES-HITECHCLOUD.md).
<!-- /hitechcloud:keep -->

## Tài liệu dự án

[Giấy phép](LICENSE) · [Thông báo pháp lý](NOTICE) · [Chính sách bảo mật](SECURITY.md) · [Đóng góp](CONTRIBUTING.md) · [Quy tắc ứng xử](CODE_OF_CONDUCT.md) · [Hỗ trợ](SUPPORT.md)
