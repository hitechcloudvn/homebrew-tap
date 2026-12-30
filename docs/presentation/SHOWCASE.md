<p align="center"><img src="images/banner-en.png" alt="HiTechCloud Homebrew Tap"></p>

# HiTechCloud Homebrew Tap: showcase

**English** · [Tiếng Việt](SHOWCASE.vi.md) · [Back to README](../../README.md)

Install HiTechCloud Mail and the HiTechCloud CLI with one brew command each.

Download: [PowerPoint](homebrew-tap-en.pptx) · [PDF](homebrew-tap-en.pdf)

Full set in Vietnamese: [deck](homebrew-tap-day-du-vi.pdf) · [catalog](homebrew-tap-catalog-vi.pdf) · [handbook](homebrew-tap-so-tay-ky-thuat-vi.pdf) · [guides](../vi/README.md)

## Why install through Homebrew

| Before | With this project |
| --- | --- |
| Find the right disk image for your Mac | One command picks Apple silicon or Intel |
| This build of the mail app has no built-in updater | brew upgrade installs the newest release |
| Checking a download by hand is easy to skip | Homebrew stops if the SHA-256 does not match |

## What the tap contains

<img src="images/features-en.png" alt="hitechcloud-mail; hitechcloud-cli; Checksums; Clean removal">

## From a release to your Mac

<img src="images/flow-en.png" alt="Release → Update → Check → Install">

## What is in the repository

| Part | What it does |
| --- | --- |
| Casks/hitechcloud-mail.rb | The Mac app |
| Formula/hitechcloud-cli.rb | The command line client |
| cask_renames.json | Moves users of the old cask name to the new one |
| tools/rebrand/ | Script that applies the HiTechCloud changes to upstream |
| NOTICE, CHANGES-HITECHCLOUD.md | Origin of the cask and the list of changes |

## Install the mail app

1. Install Homebrew if you do not have it
2. Run the cask command
3. Open the app once, then choose Open Anyway in System Settings › Privacy & Security (macOS 12 to 14: right-click › Open)

```bash
# HiTechCloud Mail for Mac
brew install --cask hitechcloudvn/tap/hitechcloud-mail

# HiTechCloud command line client, macOS and Linux
brew install hitechcloudvn/tap/hitechcloud-cli

# later
brew upgrade
```

## Before the first start

- **Not notarized by Apple.** The app has an ad hoc signature, so macOS shows a warning at first start
- **Removal keeps your data.** Use --zap to delete the local mail store and settings too
- **Pre-releases are left out.** The tap follows normal releases only

## Deck preview

[<img src="images/deck-en.png" alt="Deck preview">](homebrew-tap-en.pdf)
