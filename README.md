<p align="center"><img src="docs/presentation/images/banner-en.png" alt="HiTechCloud Homebrew Tap: Install HiTechCloud Mail and the HiTechCloud CLI with one brew command each"></p>

# HiTechCloud Homebrew Tap

**English** · [Tiếng Việt](README.vi.md)

The Homebrew tap of HiTechCloud. It holds a cask for [HiTechCloud Mail for Mac](https://github.com/hitechcloudvn/hitechcloud-mail-desktop) and a formula for the HiTechCloud command line client. Homebrew downloads the files from their GitHub releases and compares them with the checksums stored here.

**Showcase**: [features, flow, components](docs/presentation/SHOWCASE.md) · **Overview deck**: [PowerPoint](docs/presentation/homebrew-tap-en.pptx), [PDF](docs/presentation/homebrew-tap-en.pdf)

**Full set in Vietnamese**: [guides](docs/vi/README.md) · [deck](docs/presentation/homebrew-tap-day-du-vi.pdf) · [catalog](docs/presentation/homebrew-tap-catalog-vi.pdf) · [handbook](docs/presentation/homebrew-tap-so-tay-ky-thuat-vi.pdf)

<p align="center"><img src="docs/presentation/images/features-en.png" alt="What the tap contains: hitechcloud-mail; hitechcloud-cli; Checksums; Clean removal"></p>

## How it works

<p align="center"><img src="docs/presentation/images/flow-en.png" alt="Release → Update → Check → Install"></p>

## Install

```sh
brew install --cask hitechcloudvn/tap/hitechcloud-mail
```

Homebrew adds the tap, trusts HiTechCloud Mail's cask (you named it in full, so you chose it), checks the download
against its checksum, and puts `HiTechCloudMail.app` in your Applications folder. With the short name after `brew tap`,
Homebrew 6 may ask for `brew trust --cask hitechcloudvn/tap/hitechcloud-mail` first.

HiTechCloud Mail needs macOS 12 Monterey or later, on Apple silicon or Intel.

The app is signed ad hoc by HiTechCloud, not with an Apple Developer ID, and is not notarized, so
macOS blocks it the first time:

- **macOS 15 or later:** open the app once, then choose **System Settings › Privacy & Security › Open Anyway**.
- **macOS 12 to 14:** right-click the app › **Open**.

Or run `xattr -dr com.apple.quarantine /Applications/HiTechCloudMail.app` after installing. Homebrew has disabled its
`--no-quarantine` option.

## Updates

This build of HiTechCloud Mail does not update itself: Homebrew does. To get the newest release:

```sh
brew upgrade --cask hitechcloud-mail
```

## Uninstall

```sh
brew uninstall --cask hitechcloud-mail
```

That removes the app and keeps your settings and the mail HiTechCloud Mail keeps on this Mac. To remove those too:

```sh
brew uninstall --zap --cask hitechcloud-mail
```

This deletes `~/Library/Application Support/HiTechCloud Mail` (the encrypted mail store and settings), `~/Library/Caches/HiTechCloud Mail`
and HiTechCloud Mail's preferences. Your mail stays with your provider. The sign-ins HiTechCloud Mail kept in the Keychain are not
touched; remove them in Keychain Access if you want them gone too.

## How the cask is kept current

[`Casks/hitechcloud-mail.rb`](Casks/hitechcloud-mail.rb) points at the disk image of a
[desktop release](https://github.com/hitechcloudvn/hitechcloud-mail-desktop/releases), with its SHA-256. Each release of the app
updates the version and checksum here, so the tap always installs the newest HiTechCloud Mail. Pre-releases are left out.

Questions or problems: open an issue on [hitechcloudvn/hitechcloud-mail-desktop](https://github.com/hitechcloudvn/hitechcloud-mail-desktop/issues), or
contact [HiTechCloud Support](https://support.hitechcloud.vn).

## HiTechCloud CLI

The tap also has the HiTechCloud command-line client ([`Formula/hitechcloud-cli.rb`](Formula/hitechcloud-cli.rb)):

```sh
brew install hitechcloudvn/tap/hitechcloud-cli
```

## License

[![License: MIT](https://img.shields.io/badge/license-MIT-3da639?style=flat)](LICENSE)
[![HiTechCloud Support](https://img.shields.io/badge/support-HiTechCloud-0b6fb8?style=flat)](https://support.hitechcloud.vn)

<!-- hitechcloud:keep -->
MIT (see [LICENSE](LICENSE)). The HiTechCloud Mail cask is a modified version of the Nimbra tap
(https://github.com/nimbra-mail/homebrew-tap); see [NOTICE](NOTICE) and [CHANGES-HITECHCLOUD.md](CHANGES-HITECHCLOUD.md).
<!-- /hitechcloud:keep -->

## Project documents

[License](LICENSE) · [Notices](NOTICE) · [Security policy](SECURITY.md) · [Contributing](CONTRIBUTING.md) · [Code of conduct](CODE_OF_CONDUCT.md) · [Support](SUPPORT.md)
