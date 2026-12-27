# HiTechCloud changes to the Nimbra Homebrew tap

This tap holds HiTechCloud's Homebrew casks and formulae. Its HiTechCloud Mail cask is a
modified version of the Nimbra tap, `https://github.com/nimbra-mail/homebrew-tap`
(MIT License, Copyright (c) 2026 Luan Gjokaj, see LICENSE and NOTICE).

| | |
| --- | --- |
| Upstream | https://github.com/nimbra-mail/homebrew-tap |
| Based on | 9d3cd0cac1bf2f0f40b78af1c2832a93000146bd |
| Modified | 2026-12-27, by Pho Tue Software Solutions JSC (HiTechCloud) |
| License | MIT (upstream's, kept unchanged; the modifications use the same license) |

## 2026-12-27

1. Upstream's history is merged into this repository (`--allow-unrelated-histories`), next to
   what the tap already had.
2. `Casks/nimbra.rb` becomes `Casks/hitechcloud-mail.rb`: it installs `HiTechCloudMail.app` from
   the releases of https://github.com/hitechcloudvn/hitechcloud-mail-desktop, for Apple silicon
   and Intel, with the checksums of those disk images.
3. The cask no longer says `auto_updates`: this build of the app has no update feed, so
   `brew upgrade` updates it.
4. The earlier `hitechcloud-mail-desktop` cask (which pointed at a file that did not exist) is
   removed; `cask_renames.json` moves anyone who installed it to `hitechcloud-mail`.
5. README rebranded, with how to open an app that is signed ad hoc and not notarized.
6. CI runs `brew style` and `brew audit` on the cask.
7. `tools/rebrand/` is the script that made these changes from upstream; it can be run again
   after merging upstream.

## Signing

The disk images are signed ad hoc by HiTechCloud (no Apple Developer ID) and not notarized.
