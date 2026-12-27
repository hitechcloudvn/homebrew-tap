<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/assets/icon-dark.png" />
    <img src="https://vcdn-image-global.hitechcloud.vn/sites/hitechcloud/uploads/2025/01/hitechcloudvn.svg" alt="HiTechCloud" width="128" height="128" />
  </picture>

  <h1>HiTechCloud Mail Desktop for Homebrew</h1>

  <p><strong>One command, and HiTechCloud Mail Desktop is on your Mac.</strong></p>

  <p>
    The Homebrew tap for <a href="https://github.com/hitechcloudvn/hitechcloud-mail-desktop">HiTechCloud Mail Desktop for Mac</a>, the calm, fast email client.<br />
    It installs the same signed and notarized app as <a href="https://HiTechCloud Mail Desktop.me/download">HiTechCloud Mail Desktop.me/download</a>, straight from its GitHub release.
  </p>

  <p>
    <img src="https://img.shields.io/badge/Homebrew-cask-fbb040?style=flat&logo=homebrew&logoColor=white" alt="Homebrew cask" />
    <img src="https://img.shields.io/badge/macOS-13%2B-black?style=flat&logo=apple" alt="macOS 13 or newer" />
    <img src="https://img.shields.io/badge/Apple%20silicon-arm64-555?style=flat" alt="Apple silicon" />
    <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-3da639?style=flat" alt="MIT license" /></a>
  </p>

  <p>
    <a href="#install">Install</a> ·
    <a href="#updates">Updates</a> ·
    <a href="#uninstall">Uninstall</a> ·
    <a href="#how-the-cask-is-kept-current">How it's kept current</a> ·
  </p>
</div>

## Install

```sh
brew install --cask hitechcloud-mail-desktop/tap/hitechcloud-mail-desktop
```

That's all: Homebrew adds the tap, trusts HiTechCloud Mail Desktop's cask (named in full, so you chose it), checks the download
against its checksum, and puts `HiTechCloud Mail Desktop.app` in your Applications folder.

HiTechCloud Mail Desktop needs a Mac with Apple silicon and macOS 13 Ventura or later.

## Updates

HiTechCloud Mail Desktop updates itself, as it does when installed from the website: it checks for a new version and installs it
when you're ready. The cask says so (`auto_updates true`), so `brew upgrade` leaves it to the app. To have Homebrew
install the latest version anyway:

```sh
brew upgrade --cask --greedy hitechcloud-mail-desktop
```

## Uninstall

```sh
brew uninstall --cask hitechcloud-mail-desktop
```

That removes the app and keeps your settings and the mail HiTechCloud Mail Desktop keeps on this Mac. To remove those too:

```sh
brew uninstall --zap --cask hitechcloud-mail-desktop
```

This deletes `~/Library/Application Support/HiTechCloud Mail Desktop` (the encrypted mail store and settings), `~/Library/Caches/HiTechCloud Mail Desktop`
and HiTechCloud Mail Desktop's preferences. Your mail stays with your provider. The sign-ins HiTechCloud Mail Desktop kept in the Keychain are not
touched; remove them in Keychain Access if you want them gone too.

## How the cask is kept current

[`Casks/hitechcloud-mail-desktop.rb`](Casks/hitechcloud-mail-desktop.rb) points at the notarized disk image of a
[desktop release](https://github.com/hitechcloudvn/hitechcloud-mail-desktop-core/releases), with its SHA-256. Each release of the app
updates the version and checksum here, so the tap always installs the newest HiTechCloud Mail Desktop. Pre-releases are left out.

Questions or problems: open an issue on [hitechcloud-mail-desktop-mail/desktop](https://github.com/hitechcloudvn/hitechcloud-mail-desktop/issues), or
