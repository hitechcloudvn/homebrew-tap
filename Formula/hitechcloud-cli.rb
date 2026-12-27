# Homebrew formula for the HiTechCloud CLI (prebuilt binaries from the GitHub Release).
# Install: brew install hitechcloudvn/tap/hitechcloud-cli
class HitechcloudCli < Formula
  desc "Command-line client for the HiTechCloud User API and MCP installers"
  homepage "https://github.com/hitechcloudvn/hitechcloud-cli"
  version "0.2.1"
  license "MIT"

  livecheck do
    url :stable
    strategy :github_latest
  end

  on_macos do
    on_arm do
      url "https://github.com/hitechcloudvn/hitechcloud-cli/releases/download/v0.2.1/hitechcloud_0.2.1_darwin_arm64.tar.gz"
      sha256 "8f43876ca2dfba579156a8cb724acd5bb25a837122da4a17688fb79c6c3d3331"
    end
    on_intel do
      url "https://github.com/hitechcloudvn/hitechcloud-cli/releases/download/v0.2.1/hitechcloud_0.2.1_darwin_amd64.tar.gz"
      sha256 "d3688165fdc9c946c7b1d44caa798a88a1ba58f816a3f70bf4502057348965f1"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/hitechcloudvn/hitechcloud-cli/releases/download/v0.2.1/hitechcloud_0.2.1_linux_arm64.tar.gz"
      sha256 "b858864ff90775fcc4ce7ee92748416b6017204bd82249e5506fae1c7799faef"
    end
    on_intel do
      url "https://github.com/hitechcloudvn/hitechcloud-cli/releases/download/v0.2.1/hitechcloud_0.2.1_linux_amd64.tar.gz"
      sha256 "1ac1723dccc7145d82baef354964a9257f360e107d06c4d4428e2f7c890b63f3"
    end
  end

  def install
    bin.install "hitechcloud"
  end

  test do
    assert_match "hitechcloud v#{version}", shell_output("#{bin}/hitechcloud --version")
  end
end
