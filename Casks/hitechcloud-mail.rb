cask "hitechcloud-mail" do
  arch intel: "-Intel"

  version "0.1.91-hitechcloud.3"
  sha256 arm:   "fa3c682b23785d8ce7d854d1a48a48771dbe95da7597ba87ba2e1a4f5d96e813",
         intel: "a484edda1d44575409214c327a72bff4110a268be20d67baa05a4e96b738632c"

  url "https://github.com/hitechcloudvn/hitechcloud-mail-desktop/releases/download/v#{version}/HiTechCloudMail#{arch}-#{version}.dmg"
  name "HiTechCloud Mail"
  desc "Calm, fast email client"
  homepage "https://hitechcloud.vn/"

  livecheck do
    url :url
    regex(/^v?(\d+(?:\.\d+)+-hitechcloud\.\d+)$/i)
    strategy :github_latest
  end

  depends_on macos: :monterey

  app "HiTechCloudMail.app"

  zap trash: [
    "~/Library/Application Support/HiTechCloud Mail",
    "~/Library/Caches/HiTechCloud Mail",
    "~/Library/Logs/HiTechCloud Mail",
    "~/Library/Preferences/vn.hitechcloud.mail.plist",
    "~/Library/Saved Application State/vn.hitechcloud.mail.savedState",
  ]
end
