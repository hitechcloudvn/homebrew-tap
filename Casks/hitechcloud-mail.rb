cask "hitechcloud-mail" do
  arch arm: "", intel: "-Intel"

  version "0.1.88-hitechcloud.1"
  sha256 arm:   "60805de4695eeb495baf7672841e0fb042e9cd556add4c770754259f6863b597",
         intel: "aca54fc490aac74be755b9f0be27a915487b97d697b05aaa93c264e2295271f5"

  url "https://github.com/hitechcloudvn/hitechcloud-mail-desktop/releases/download/v#{version}/HiTechCloudMail#{arch}-#{version}.dmg"
  name "HiTechCloud Mail"
  desc "Calm, fast email client"
  homepage "https://hitechcloud.vn/"

  livecheck do
    url :url
    regex(/^v?(\d+(?:\.\d+)+-hitechcloud\.\d+)$/i)
    strategy :github_latest
  end

  depends_on macos: ">= :monterey"

  app "HiTechCloudMail.app"

  zap trash: [
    "~/Library/Application Support/HiTechCloud Mail",
    "~/Library/Caches/HiTechCloud Mail",
    "~/Library/Logs/HiTechCloud Mail",
    "~/Library/Preferences/vn.hitechcloud.mail.plist",
    "~/Library/Saved Application State/vn.hitechcloud.mail.savedState",
  ]
end
