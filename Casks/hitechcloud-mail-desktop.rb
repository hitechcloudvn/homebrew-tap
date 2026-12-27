cask "hitechcloud-mail-desktop" do
  version "0.1.88"
  sha256 "b316aa8f3d1d450785d5b346d45ff0a77fc60532ab7634c224130a9616755869"

  url "https://github.com/hitechcloudvn/hitechcloud-mail-desktop/releases/download/v#{version}/HiTechCloud Mail Desktop-#{version}.dmg"
  name "HiTechCloud Mail Desktop"
  desc "Calm, fast email client"
  homepage "https://hitechcloud.vn/"

  livecheck do
    url :url
    strategy :github_latest
  end

  auto_updates true
  depends_on arch: :arm64
  depends_on macos: :monterey

  app "HiTechCloud Mail Desktop.app"

  zap trash: [
    "~/Library/Application Support/HiTechCloud Mail Desktop",
    "~/Library/Caches/HiTechCloud Mail Desktop",
    "~/Library/Preferences/com.riangle.hitechcloud-mail-desktop.plist",
    "~/Library/Saved Application State/com.riangle.hitechcloud-mail-desktop.savedState",
  ]
end
