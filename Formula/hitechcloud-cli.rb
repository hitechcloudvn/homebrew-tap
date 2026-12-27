# Homebrew formula for the HiTechCloud CLI (prebuilt binaries from the GitHub Release).
# Install: brew install hitechcloudvn/tap/hitechcloud-cli
class HitechcloudCli < Formula
  desc "Command-line client for the HiTechCloud User API and MCP installers"
  homepage "https://github.com/hitechcloudvn/hitechcloud-cli"
  license "MIT"

  livecheck do
    url :stable
    strategy :github_latest
  end

  on_macos do
    on_arm do
      url "https://github.com/hitechcloudvn/hitechcloud-cli/releases/download/v0.3.0/hitechcloud_0.3.0_darwin_arm64.tar.gz"
      sha256 "d846bd594d2470be19fe4d3edd223425f018a492e283183da00a3a38bfee8be4"
    end
    on_intel do
      url "https://github.com/hitechcloudvn/hitechcloud-cli/releases/download/v0.3.0/hitechcloud_0.3.0_darwin_amd64.tar.gz"
      sha256 "53df0d8977235b30d3f9c664e7973f9351e0ecb5c84d1d09687cb4fa1112dc77"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/hitechcloudvn/hitechcloud-cli/releases/download/v0.3.0/hitechcloud_0.3.0_linux_arm64.tar.gz"
      sha256 "261bd0066b4b2d5d68de225740962a42f521488b6032288517a702fae7fe66c5"
    end
    on_intel do
      url "https://github.com/hitechcloudvn/hitechcloud-cli/releases/download/v0.3.0/hitechcloud_0.3.0_linux_amd64.tar.gz"
      sha256 "24805631fff34fc225e6478726f0c4768eaab9e0748df1a8b3737696ccad4764"
    end
  end

  def install
    bin.install "hitechcloud"
  end

  test do
    assert_match "hitechcloud v#{version}", shell_output("#{bin}/hitechcloud --version")
  end
end
