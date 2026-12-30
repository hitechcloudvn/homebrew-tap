cask "hitechcloud-mail" do
  arch intel: "-Intel"

  version "0.1.91-hitechcloud.1"
  sha256 arm:   "dd78cded800e12e30c7810e6a82cae2bf05f4c34b9f6e4670991bc40bf6fbf6a",
         intel: "903a51d5199f053fd5c336508b225128ba1defb2343a2d10bc19506dc6fd6040"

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
