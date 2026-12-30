cask "hitechcloud-mail" do
  arch intel: "-Intel"

  version "0.1.91-hitechcloud.4"
  sha256 arm:   "e6be238620c90bd7f843fe7f280501f1e8fc2802923fc0d51c465079b9ff8889",
         intel: "adb9138bba6e153c484982d89dad44b4e0560c3926fa2ab5ef3ab715236ae1f3"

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
