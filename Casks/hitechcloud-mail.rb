cask "hitechcloud-mail" do
  arch intel: "-Intel"

  version "0.1.90-hitechcloud.1"
  sha256 arm:   "ba2b5e3a8f4bd35f9e48adaf4738f9412ef6a64631198fdcb6b76f756bd7f766",
         intel: "7b178fc7adb7d82a0cd2d482c18ea7b9940cc37b2e71f90ac687652cf35f13b9"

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
