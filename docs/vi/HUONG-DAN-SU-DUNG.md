# Hướng dẫn cài HiTechCloud Mail bằng Homebrew

> Các lệnh dưới đây được đối chiếu với cask và tài liệu của Homebrew. Khi soạn tài liệu này chưa chạy thử trên máy Mac.

## Trước khi cài

| Thành phần | Yêu cầu |
| --- | --- |
| HiTechCloud Mail | macOS 12 Monterey trở lên, chip Apple hoặc Intel |
| Homebrew | Hỗ trợ đầy đủ trên macOS 15 trở lên với chip Apple. Máy Intel và macOS cũ được hỗ trợ hạn chế |

```sh
sw_vers -productVersion   # phiên bản macOS
uname -m                  # arm64: chip Apple, x86_64: Intel
brew --version            # đã có Homebrew chưa
```

Chưa có Homebrew thì cài theo hướng dẫn ở [brew.sh](https://brew.sh). Máy không cài được Homebrew thì tải tệp `.dmg` từ [trang phát hành](https://github.com/hitechcloudvn/hitechcloud-mail-desktop/releases/latest).

## Cài đặt

```sh
brew install --cask hitechcloudvn/tap/hitechcloud-mail
```

Homebrew thêm tap, tải tệp `.dmg`, đối chiếu mã băm, rồi chép `HiTechCloudMail.app` vào Applications.

**Hãy dùng tên đầy đủ như trên.** Từ Homebrew 6, tap ngoài danh sách chính phải được tin cậy trước khi dùng. Gõ tên đầy đủ là bạn đã chỉ rõ nguồn, và Homebrew tin riêng cask này. Nếu bạn dùng tên ngắn sau `brew tap`, có thể phải chạy thêm:

```sh
brew trust --cask hitechcloudvn/tap/hitechcloud-mail
```

Kiểm tra kết quả:

```sh
brew list --cask --versions hitechcloud-mail
```

## Mở lần đầu

Ứng dụng chưa được Apple công chứng, nên Gatekeeper chặn ở lần mở đầu. Gatekeeper là phần của macOS kiểm ứng dụng tải từ mạng.

### macOS 15 trở lên

1. Mở ứng dụng một lần. macOS báo chặn, bạn đóng hộp thoại.
2. Mở **System Settings › Privacy & Security**, kéo xuống phần **Security**.
3. Chọn **Open Anyway**. Nút này hiện trong khoảng một giờ sau lần mở bị chặn.
4. Nhập mật khẩu máy.

### macOS 12 đến 14

Trong Applications, giữ Control và nhấp vào ứng dụng, chọn **Open**, rồi chọn **Open** lần nữa. Cách này không còn dùng được từ macOS 15.

### Dùng lệnh

```sh
xattr -dr com.apple.quarantine /Applications/HiTechCloudMail.app
```

Lệnh này gỡ dấu cách ly mà macOS gắn vào tệp tải từ mạng. Chỉ dùng khi bạn đã cài từ tap này và tin nguồn đó.

Đừng dùng `--no-quarantine`: Homebrew đã tắt tuỳ chọn này.

## Kết nối hộp thư

Màn hình đầu tiên hỏi dịch vụ thư của bạn. Gmail dùng mật khẩu ứng dụng tạo trong Tài khoản Google. Đăng nhập Outlook qua HiTechCloud ID dùng được khi HiTechCloud mở tính năng này. Dịch vụ khác thì chọn **Địa chỉ khác**. Hướng dẫn đầy đủ nằm trong [tài liệu của ứng dụng](https://github.com/hitechcloudvn/hitechcloud-mail-desktop).

## Cập nhật

```sh
brew update
brew outdated --cask
brew upgrade --cask hitechcloud-mail
```

Thư và thiết lập được giữ. Vì bản mới cũng chưa công chứng, macOS có thể chặn lại: làm lại phần [Mở lần đầu](#mở-lần-đầu). macOS cũng có thể hỏi quyền đọc Keychain, bạn cho phép để ứng dụng đọc phiên đăng nhập đã lưu.

## Gỡ cài đặt

```sh
brew uninstall --cask hitechcloud-mail         # giữ dữ liệu
brew uninstall --zap --cask hitechcloud-mail   # xoá cả dữ liệu trên máy
brew untap hitechcloudvn/tap                   # bỏ tap, khi không dùng nữa
```

`--zap` chuyển năm mục trong `~/Library` vào Thùng rác:

| Mục | Chứa gì |
| --- | --- |
| `Application Support/HiTechCloud Mail` | Kho thư đã mã hoá và thiết lập |
| `Caches/HiTechCloud Mail` | Bộ nhớ đệm |
| `Logs/HiTechCloud Mail` | Nhật ký |
| `Preferences/vn.hitechcloud.mail.plist` | Tuỳ chọn |
| `Saved Application State/vn.hitechcloud.mail.savedState` | Trạng thái cửa sổ |

Thư ở nhà cung cấp không bị ảnh hưởng. Phiên đăng nhập trong Keychain cũng còn, muốn xoá thì dùng ứng dụng Keychain Access.

## Tự kiểm mã băm

```sh
brew fetch --cask hitechcloudvn/tap/hitechcloud-mail
shasum -a 256 "$(brew --cache --cask hitechcloudvn/tap/hitechcloud-mail)"
brew cat --cask hitechcloudvn/tap/hitechcloud-mail
```

Chuỗi do `shasum` in ra phải trùng dòng `arm` hoặc `intel` trong cask. Bản phát hành còn có tệp `SHA256SUMS.txt` để đối chiếu.

Mã băm cho biết tệp đúng là tệp mà tap ghi. Nó không thay cho việc công chứng của Apple.

## Công cụ dòng lệnh

```sh
brew install hitechcloudvn/tap/hitechcloud-cli
hitechcloud --version
```

## Xử lý lỗi

| Bạn thấy | Nguyên nhân | Cách xử lý |
| --- | --- | --- |
| `SHA-256 mismatch` | Tệp hỏng hoặc khác tệp mà tap ghi | Chạy `brew cleanup -s`, `brew update`, thử lại. Vẫn lỗi thì đừng cài và báo cho dự án |
| Tap chưa được tin cậy | Homebrew 6 và tên ngắn | Dùng tên đầy đủ hoặc `brew trust` |
| `--no-quarantine` bị từ chối | Homebrew đã tắt tuỳ chọn | Bỏ tuỳ chọn, dùng Open Anyway |
| Ứng dụng đã tồn tại trong Applications | Bạn từng kéo tay từ tệp `.dmg` | Xoá bản cũ rồi cài. Nếu cùng phiên bản thì thêm `--adopt` |
| Không thấy nút Open Anyway | Đã quá một giờ hoặc chưa thử mở | Mở ứng dụng lại một lần |
| `brew upgrade` nói đã mới nhất | Tap chưa cập nhật | Chạy `brew update`. Bản mới cũng có thể chưa vào tap |
| Cần macOS mới hơn | Máy dưới macOS 12 | Không cài được trên máy này |

## Câu hỏi thường gặp

**Gỡ rồi cài lại có mất thư không?** Không, nếu bạn không dùng `--zap`.

**Cài được bản cũ không?** Tap chỉ giữ bản hiện tại. Tải bản cũ ở trang phát hành.

**Có bản cho Windows và Linux không?** Có, ở trang phát hành của ứng dụng.

**Homebrew có tự cập nhật ứng dụng không?** Không tự chạy. Bạn chạy `brew upgrade` khi muốn.
