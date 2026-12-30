<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/assets/icon-dark.png" />
    <img src=".github/assets/icon-light.png" alt="HiTechCloud Mail" width="128" height="128" />
  </picture>

  <h1>HiTechCloud Mail for Homebrew</h1>

  <p><strong>English</strong> · <a href="README.vi.md">Tiếng Việt</a></p>

  <p><strong>One command, and HiTechCloud Mail is on your Mac.</strong></p>

  <p>
    The Homebrew tap for <a href="https://github.com/hitechcloudvn/hitechcloud-mail-desktop">HiTechCloud Mail for Mac</a>, the calm, fast email client.<br />
    It installs the same app (self-signed with an ad-hoc signature, not notarized by Apple) as <a href="https://github.com/hitechcloudvn/hitechcloud-mail-desktop/releases/latest">github.com/hitechcloudvn/hitechcloud-mail-desktop/releases/latest</a>, straight from its GitHub release.
  </p>

  <p>
    <img src="https://img.shields.io/badge/Homebrew-cask-fbb040?style=flat&logo=homebrew&logoColor=white" alt="Homebrew cask" />
    <img src="https://img.shields.io/badge/macOS-12%2B-black?style=flat&logo=apple" alt="macOS 12 or newer" />
    <img src="https://img.shields.io/badge/macOS-arm64%20%7C%20x86__64-555?style=flat" alt="Apple silicon and Intel" />
    <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-3da639?style=flat" alt="MIT license" /></a>
    <a href="https://support.hitechcloud.vn"><img src="https://img.shields.io/badge/support-HiTechCloud-0b6fb8?style=flat" alt="HiTechCloud Support" /></a>
  </p>

  <p>
    <a href="#install">Install</a> ·
    <a href="#updates">Updates</a> ·
    <a href="#uninstall">Uninstall</a> ·
    <a href="#how-the-cask-is-kept-current">How it's kept current</a> ·
    <a href="#hitechcloud-cli">HiTechCloud CLI</a> ·
    <a href="https://support.hitechcloud.vn">Support</a>
  </p>
</div>

## Install

```sh
brew install --cask hitechcloudvn/tap/hitechcloud-mail
```

That's all: Homebrew adds the tap, trusts HiTechCloud Mail's cask (named in full, so you chose it), checks the download
against its checksum, and puts `HiTechCloudMail.app` in your Applications folder.

HiTechCloud Mail needs macOS 12 Monterey or later, on Apple silicon or Intel.

The app is signed ad hoc by HiTechCloud, not with an Apple Developer ID, and is not notarized. Homebrew's
`--no-quarantine` (or `xattr -dr com.apple.quarantine /Applications/HiTechCloudMail.app` after installing) lets
macOS open it without the Gatekeeper warning; otherwise right-click the app › Open the first time.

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
come say hi on [HiTechCloud Support](https://support.hitechcloud.vn).

## HiTechCloud CLI

The tap also has the HiTechCloud command-line client ([`Formula/hitechcloud-cli.rb`](Formula/hitechcloud-cli.rb)):

```sh
brew install hitechcloudvn/tap/hitechcloud-cli
```

## License

<!-- hitechcloud:keep -->
MIT (see [LICENSE](LICENSE)). The HiTechCloud Mail cask is a modified version of the Nimbra tap
(https://github.com/nimbra-mail/homebrew-tap); see [NOTICE](NOTICE) and [CHANGES-HITECHCLOUD.md](CHANGES-HITECHCLOUD.md).
<!-- /hitechcloud:keep -->
