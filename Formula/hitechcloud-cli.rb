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
      url "https://github.com/hitechcloudvn/hitechcloud-cli/releases/download/v0.2.2/hitechcloud_0.2.2_darwin_arm64.tar.gz"
      sha256 "183938c67b9512101a0b3bb71f370c555e49365a24812f1ffb78058e7462d9d3"
    end
    on_intel do
      url "https://github.com/hitechcloudvn/hitechcloud-cli/releases/download/v0.2.2/hitechcloud_0.2.2_darwin_amd64.tar.gz"
      sha256 "9bf12c550829073295a1a1fa45173bb0475760e5b030b5e52a6a389884a9d126"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/hitechcloudvn/hitechcloud-cli/releases/download/v0.2.2/hitechcloud_0.2.2_linux_arm64.tar.gz"
      sha256 "7abb34220503e5985f98b332fca8e10bf62c11883749c217dcdbe623cc9c6ed3"
    end
    on_intel do
      url "https://github.com/hitechcloudvn/hitechcloud-cli/releases/download/v0.2.2/hitechcloud_0.2.2_linux_amd64.tar.gz"
      sha256 "92af6af227610d3417c653b7626d5952fe45603612210edf668e275fefbee325"
    end
  end

  def install
    bin.install "hitechcloud"
  end

  test do
    assert_match "hitechcloud v#{version}", shell_output("#{bin}/hitechcloud --version")
  end
end
