#!/bin/bash
# Build the v0.10.1 CodeQL Swift runtime: the patched extractor from the CodeQL 2.27.7
# source, and the patched swift-all 6.8.9 pack set.
#
# The recipe is v0.10.0's. The source, Bazel and pack versions move to 2.27.7's own; the
# prebuilt Swift libraries, the extractor patch and the pack patch hunks do not change.
#
# Usage: build_codeql_runtime.sh fetch|packs|extractor WORK_DIR STOCK_PACKS CODEQL
#   WORK_DIR     git-ignored build directory (needs about 5 GB)
#   STOCK_PACKS  the pinned v0.10.1 pack directory (holds codeql/swift-all/6.8.9)
#   CODEQL       the pinned 2.27.7 CLI
set -euo pipefail
step=$1; work=$(mkdir -p "$2" && cd "$2" && pwd); stock=$(cd "$3" && pwd); codeql=$4
repo=$(cd "$(dirname "$0")/../../../../.." && pwd)
commit=63cac45196d6e6be667dc685c7cf59e6bbf0f730   # tag codeql-cli/v2.27.7
bazel=bazel-9.3.1-darwin-arm64                      # the source's .bazelversion
picosha=PicoSHA2-27fcf6979298949e8a462e16d09a0351c18fcaf2.tar.zst
source=$work/codeql-$commit
repair=$repo/adapters/codeql/swift-entry-extractor-v1/repair.patch
version=6.8.9; patched=$version-dfb.entry2

get() {  # name url sha256
  [ -f "$1" ] || { curl -fsSL --retry 3 -o "$1.part" "$2" && mv "$1.part" "$1"; }
  echo "$3  $1" | shasum -a 256 -c -
}

fetch() {
  mkdir -p "$work/downloads"; cd "$work/downloads"
  local media=https://media.githubusercontent.com/media/github/codeql/$commit/swift/third_party/resources
  get "$bazel" "https://github.com/bazelbuild/bazel/releases/download/9.3.1/$bazel" 19c4958626e0e3a564a61c2e85eeaab97b550a30632b82341191aa61ed0ccc1b
  get "codeql-source-$commit.tar.gz" "https://codeload.github.com/github/codeql/tar.gz/$commit" 18c2217d90d7f430c8e6434269a4daf42c7d500cafec7b70362ef0b3dfa3c06f
  get swift-prebuilt-macos.tar.zst "$media/swift-prebuilt-macos.tar.zst" f5fddabc442a5c7664be4f022f09889177f420477060c1199eb714394987ad93
  get resource-dir-macos.zip "$media/resource-dir-macos.zip" 0589f8b61a87447d03b4b81b915f6b341ff8bcb123effda586cba46cc9487bd6
  get "$picosha" "$media/$picosha" 3082b319e6281be54b77b7619a38e5718266fca5e693bc4e23dd76bb17bc6420
}

extractor() {
  [ ! -e "$work/candidate-extractor" ] || { echo "candidate-extractor exists; use a new WORK_DIR" >&2; exit 1; }
  rm -rf "$source" "$work/compiler-prebuilt"
  tar -xzf "$work/downloads/codeql-source-$commit.tar.gz" -C "$work"
  patch -s -p1 --forward --no-backup-if-mismatch -d "$source" < "$repair"
  # The source archive holds Git LFS pointers for these two.
  cp "$work/downloads/resource-dir-macos.zip" "$work/downloads/$picosha" "$source/swift/third_party/resources/"
  mkdir -p "$work/compiler-prebuilt" "$work/tmp" "$work/xdg-cache"
  tar --zstd -xf "$work/downloads/swift-prebuilt-macos.tar.zst" -C "$work/compiler-prebuilt"
  cp "$source/swift/third_party/BUILD.swift-llvm-support.bazel" "$work/compiler-prebuilt/BUILD.bazel"
  : > "$work/compiler-prebuilt/REPO.bazel"
  chmod +x "$work/downloads/$bazel"
  cd "$source"
  local clt=/Library/Developer/CommandLineTools
  local sysroot=-isysroot:$clt/SDKs/MacOSX.sdk
  env TMPDIR="$work/tmp" XDG_CACHE_HOME="$work/xdg-cache" "$work/downloads/$bazel" --batch \
    --output_user_root="$work/bazel-cache" --host_jvm_args=-Xmx2048m run //swift:install \
    --jobs="${BUILD_JOBS:-2}" --local_resources=cpu="${BUILD_JOBS:-2}" --local_resources=memory=4096 \
    --repository_cache="$work/repository-cache" --override_repository=swift-prebuilt-macos="$work/compiler-prebuilt" \
    --repo_env=CC=$clt/usr/bin/clang --repo_env=CXX=$clt/usr/bin/clang++ \
    --repo_env=DEVELOPER_DIR=$clt --action_env=DEVELOPER_DIR=$clt \
    "--repo_env=BAZEL_CXXOPTS=-std=c++20:$sysroot" "--repo_env=BAZEL_CONLYOPTS=$sysroot" \
    "--repo_env=BAZEL_LINKOPTS=$sysroot" --verbose_failures -- --destdir "$work/candidate-extractor/swift"
}

packs() {
  local out=$work/candidate-packs-entry2 pack name
  [ ! -e "$out" ] || { echo "candidate-packs-entry2 exists; use a new WORK_DIR" >&2; exit 1; }
  mkdir -p "$out/codeql" "$work/home-empty"
  # swift-all and the nine packs it depends on, nothing else.
  for name in swift-all concepts controlflow dataflow mad regex ssa tutorial typetracking util; do
    cp -R "$stock/codeql/$name" "$out/codeql/"
  done
  pack=$out/codeql/swift-all/$patched
  mv "$out/codeql/swift-all/$version" "$pack"
  # The library half of the extractor patch, with paths relative to the pack.
  python3 - "$repair" > "$work/repair-ql-lib.patch" <<'PY'
import re, sys
prefix = "swift/ql/lib/"
blocks = re.split(r"(?m)^(?=diff --git )", open(sys.argv[1]).read())
for block in blocks:
    if block.startswith("diff --git a/" + prefix):
        sys.stdout.write(block.replace("a/" + prefix, "a/").replace("b/" + prefix, "b/"))
PY
  patch -s -p1 --forward --no-backup-if-mismatch -d "$pack" < "$work/repair-ql-lib.patch"
  for name in user-defaults-suite-state-v4 conversion-identity-v2 ssa-property-rhs-v1 numeric-scalar-v1; do
    patch -s -p1 --forward --no-backup-if-mismatch -d "$out" < "$repo/adapters/codeql/v0.10.1/swift/patches/$name-$version.patch"
  done
  sed -i '' "s/^version: $version\$/version: $patched/" "$pack/qlpack.yml"
  grep -qx "version: $patched" "$pack/qlpack.yml"
  env HOME="$work/home-empty" "$codeql" pack install --allow-prerelease --no-strict-mode \
    --additional-packs="$out" --common-caches="$work/codeql-cache-entry2" -- "$pack"
  shasum -a 256 "$pack/swift.dbscheme" "$pack/codeql-pack.lock.yml"
}

"$step"
