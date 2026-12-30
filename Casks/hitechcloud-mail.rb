cask "hitechcloud-mail" do
  arch intel: "-Intel"

  version "0.1.91-hitechcloud.2"
  sha256 arm:   "0810ed3f05ae6a1ff970befe89330d03387c2247d0a31ef2899dcba030576880",
         intel: "297efeee4e7b50e79deefe41f8849df1879ae8f2570a31fd9bbc235191883eb6"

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
