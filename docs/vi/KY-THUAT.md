# Tài liệu kỹ thuật

Tài liệu này dành cho người bảo trì tap.

## Kiến trúc

Tap là một kho Git. Homebrew sao chép kho về máy người dùng rồi đọc các tệp Ruby trong đó. Tap không chứa tệp cài đặt nào, chỉ ghi địa chỉ tải và mã băm.

```text
bản phát hành hitechcloud-mail-desktop (tệp .dmg)
        ↑ địa chỉ tải và SHA-256
Casks/hitechcloud-mail.rb  →  brew trên máy người dùng  →  /Applications
```

## Bản đồ kho mã

| Đường dẫn | Việc |
| --- | --- |
| `Casks/hitechcloud-mail.rb` | Cask của ứng dụng thư |
| `Formula/hitechcloud-cli.rb` | Formula của công cụ dòng lệnh |
| `cask_renames.json` | Chuyển `hitechcloud-mail-desktop` sang `hitechcloud-mail` |
| `.github/workflows/cask.yml` | `brew style`, `brew audit` cho cask |
| `.github/workflows/formula.yml` | Style, audit, cài và chạy thử formula |
| `tools/rebrand/` | Script áp thay đổi của HiTechCloud lên bản gốc |
| `NOTICE`, `CHANGES-HITECHCLOUD.md` | Nguồn gốc và danh sách thay đổi |

## Cask hitechcloud-mail

| Khối | Việc |
| --- | --- |
| `arch intel: "-Intel"` | Thêm `-Intel` vào tên tệp trên máy Intel |
| `version` | Phiên bản, dùng lại trong địa chỉ tải |
| `sha256 arm:, intel:` | Mã băm của từng tệp |
| `url` | `…/releases/download/v<version>/HiTechCloudMail<arch>-<version>.dmg` |
| `livecheck` | Tìm bản mới nhất trên GitHub, chỉ nhận dạng `x.y.z-hitechcloud.n` |
| `depends_on macos: :monterey` | Từ macOS 12 trở lên |
| `app` | Chép `HiTechCloudMail.app` vào Applications |
| `zap` | Năm đường dẫn dữ liệu, xem [Hướng dẫn sử dụng](HUONG-DAN-SU-DUNG.md) |

Cask không khai `auto_updates`, vì bản dựng của HiTechCloud không có nguồn cập nhật riêng. Nhờ vậy `brew upgrade` xét cả cask này.

## Formula hitechcloud-cli

Formula cài tệp dựng sẵn từ bản phát hành v0.3.0, có bốn địa chỉ và bốn mã băm cho macOS và Linux, chip arm64 và amd64. Phần `test` chạy `hitechcloud --version` và so số phiên bản.

## Đưa bản mới vào tap

Kho này không có quy trình tự sửa cask. Mỗi bản là một commit hoặc pull request.

1. Xem có bản mới không: `brew livecheck --cask hitechcloudvn/tap/hitechcloud-mail`.
2. Mở bản phát hành trên GitHub. Bản pre-release thì không đưa vào.
3. Lấy mã băm của hai tệp `.dmg` có số phiên bản trong `SHA256SUMS.txt`.
4. Sửa `version`, `sha256 arm` và `sha256 intel` trong cask.
5. Tải và kiểm: `brew fetch --cask --arch=all hitechcloudvn/tap/hitechcloud-mail`.
6. Mở pull request, tiêu đề như `feat: HiTechCloud Mail <phiên bản>`, chờ CI đạt rồi trộn.

Để thử bản sửa trên máy, liên kết thư mục làm việc vào chỗ Homebrew đọc tap, như `cask.yml` làm:

```sh
tap="$(brew --repository)/Library/Taps/hitechcloudvn/homebrew-tap"
mkdir -p "$(dirname "$tap")"
ln -s "$PWD" "$tap"      # đường dẫn này phải chưa tồn tại

brew style --cask hitechcloudvn/tap/hitechcloud-mail
brew audit --cask --strict --online hitechcloudvn/tap/hitechcloud-mail
```

Các bản ứng dụng đã có trong tap, theo `git log -- Casks`:

| Phiên bản | Ngày commit |
| --- | --- |
| 0.1.91-hitechcloud.4 | 31/12/2026 |
| 0.1.91-hitechcloud.3 | 31/12/2026 |
| 0.1.91-hitechcloud.2 | 30/12/2026 |
| 0.1.91-hitechcloud.1 | 30/12/2026 |
| 0.1.90-hitechcloud.1 | 30/12/2026 |
| 0.1.88-hitechcloud.1 | 27/12/2026 |

Bản phát hành của chính tap (v1.0.0, v1.1.0) đánh số riêng.

## CI

| Quy trình | Chạy khi | Máy | Việc |
| --- | --- | --- | --- |
| `cask.yml` | Đổi `Casks/`, `cask_renames.json` | macOS | `brew style`, `brew audit --strict --online` |
| `formula.yml` | Đổi `Formula/` | macOS, Ubuntu | Style, audit, cài, `brew test` |

CI không cài thử ứng dụng thư. Hãy cài thử trên máy Mac trước khi trộn.

## Bảo mật

- Mã băm nằm trong tap, tệp nằm ở kho ứng dụng. Thay một nơi thì Homebrew phát hiện.
- Ai ghi được vào nhánh `main` của tap thì đổi được cả địa chỉ tải lẫn mã băm. Vì vậy mọi thay đổi trong `Casks/` và `Formula/` cần được xem kỹ.
- Tệp `.dmg` ký ad hoc và chưa công chứng. Mã băm không thay cho công chứng.
- Hai quy trình CI chỉ có quyền đọc nội dung kho (`contents: read`).

Báo lỗ hổng theo [SECURITY.md](../../SECURITY.md).

## Cách mở rộng

- **Thêm ứng dụng:** tạo `Casks/<tên>.rb`, rồi thêm tên vào hai lệnh trong `cask.yml`, vì quy trình này đang ghi rõ từng cask.
- **Thêm công cụ dòng lệnh:** tạo `Formula/<tên>.rb` có khối `test`. `formula.yml` tự chạy với mọi formula.
- **Đổi tên cask:** đổi tên tệp và thêm một dòng vào `cask_renames.json`.
- **Đổi yêu cầu macOS:** sửa `depends_on macos`, sửa README và tài liệu này.

Sau khi trộn thay đổi từ dự án gốc, chạy `python3 tools/rebrand/rebrand.py tap`, rồi chạy lại với `--check`.

## Thuật ngữ

| Thuật ngữ | Nghĩa |
| --- | --- |
| Tap | Kho công thức cài đặt của Homebrew |
| Cask | Công thức cài ứng dụng có giao diện |
| Formula | Công thức cài công cụ dòng lệnh |
| SHA-256 | Hàm băm, cho một chuỗi riêng với từng nội dung tệp |
| Gatekeeper | Phần của macOS kiểm ứng dụng tải từ mạng |
| Dấu cách ly (quarantine) | Thuộc tính macOS gắn vào tệp tải từ mạng |
| Công chứng (notarization) | Apple quét ứng dụng và cấp xác nhận |
| Ký ad hoc | Chữ ký không gắn với Apple Developer ID |
| Zap | Xoá cả dữ liệu của ứng dụng khi gỡ |
| Livecheck | Cách Homebrew tìm phiên bản mới |
