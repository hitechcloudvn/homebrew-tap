<div align="center">
  <img src=".github/assets/icon-light.png" alt="HiTechCloud Mail" width="128" height="128" />

  <h1>HiTechCloud Mail cho Homebrew</h1>

  <p><a href="README.md">English</a> · <strong>Tiếng Việt</strong></p>

  <p><strong>Một lệnh là HiTechCloud Mail có trên máy Mac.</strong></p>
</div>

## Cài đặt

```sh
brew install --cask hitechcloudvn/tap/hitechcloud-mail
```

Homebrew tải ứng dụng từ [trang phát hành](https://github.com/hitechcloudvn/hitechcloud-mail-desktop/releases/latest), kiểm tra mã băm rồi đặt vào thư mục Applications. Cần macOS 12 Monterey trở lên, chip Apple hoặc Intel.

Ứng dụng do HiTechCloud tự ký, chưa có Apple Developer ID và chưa được Apple công chứng. Lần đầu mở, hãy nhấp chuột phải vào ứng dụng rồi chọn **Open**, hoặc chạy:

```sh
xattr -dr com.apple.quarantine /Applications/HiTechCloudMail.app
```

## Cập nhật

```sh
brew upgrade --cask hitechcloud-mail
```

## Gỡ cài đặt

```sh
brew uninstall --cask hitechcloud-mail
```

Lệnh trên giữ lại cài đặt và thư đã lưu trên máy. Muốn xoá cả phần đó:

```sh
brew uninstall --zap --cask hitechcloud-mail
```

Thư của bạn vẫn ở nhà cung cấp. Phiên đăng nhập trong Keychain không bị xoá; gỡ trong Keychain Access nếu muốn.

## HiTechCloud CLI

```sh
brew install hitechcloudvn/tap/hitechcloud-cli
```

## Giấy phép

MIT ([LICENSE](LICENSE)); nguồn gốc và các thay đổi ở [NOTICE](NOTICE) và [CHANGES-HITECHCLOUD.md](CHANGES-HITECHCLOUD.md). Hỗ trợ tại [HiTechCloud Support](https://support.hitechcloud.vn).
