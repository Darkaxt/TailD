#!/usr/bin/env bash
# Copyright (c) Tailscale Inc & AUTHORS
# SPDX-License-Identifier: BSD-3-Clause
set -euo pipefail

sample='VERSION_MAJOR=1
VERSION_MINOR=103
VERSION_PATCH=318
VERSION_SHORT="1.103.318"
VERSION_LONG="1.103.318-tabcdef-g123456789"
VERSION_GIT_HASH="abcdef"
VERSION_TRACK="unstable"
VERSION_XCODE="101.103.318"
VERSION_WINRES="1,103,318,0"'

expected='VERSION_MAJOR=1
VERSION_MINOR=103
VERSION_PATCH=312
VERSION_SHORT="1.103.312"
VERSION_LONG="1.103.312-tabcdef-g123456789"
VERSION_GIT_HASH="abcdef"
VERSION_TRACK="unstable"
VERSION_XCODE="101.103.312"
VERSION_WINRES="1,103,312,0"
TAILDNS_VERSION_NAME="1.103.312.3"'

actual="$(printf '%s\n' "$sample" | bash scripts/append-taildns-version.sh 3 1.103.312)"
if [[ "$actual" != "$expected" ]]; then
  diff -u <(printf '%s\n' "$expected") <(printf '%s\n' "$actual")
  exit 1
fi

source /dev/stdin <<< "$actual"
if [[ ! "$VERSION_LONG" =~ ^[0-9]+\.[0-9]+\.[0-9]+-t[0-9a-f]{6,}-g[0-9a-f]{6,}$ ]]; then
  echo "Go runtime version is malformed: $VERSION_LONG" >&2
  exit 1
fi

if ! grep -Fq 'versionName = getVersionProperty("TAILDNS_VERSION_NAME") ?: getVersionProperty("VERSION_LONG")' android/build.gradle.kts; then
  echo 'Android versionName does not prefer the TailDNS release name.' >&2
  exit 1
fi

standard_numeric_build='^v?[0-9]+\.[0-9]+\.[0-9]+\.[1-9][0-9]*$'
if [[ "1.103.312-taildns.6" =~ $standard_numeric_build ]]; then
  echo 'legacy TailDNS version unexpectedly matches the standard updater contract' >&2
  exit 1
fi
if [[ ! "1.103.312.7" =~ $standard_numeric_build || ! "v1.103.312.7" =~ $standard_numeric_build ]]; then
  echo 'corrected TailDNS version does not match the standard updater contract' >&2
  exit 1
fi

# ObtainX 2.10.00 falls back to a digit-shape comparison for non-standard
# versions. The leading v in a GitHub tag makes the legacy pair incompatible.
version_shape() {
  sed -E 's/[0-9]+/#/g' <<< "$1"
}
if [[ "$(version_shape '1.103.312-taildns.5')" == "$(version_shape 'v1.103.312-taildns.6')" ]]; then
  echo 'legacy installed and tag shapes unexpectedly reconcile' >&2
  exit 1
fi

current_sequence="${TAILDNS_VERSION_NAME##*.}"
next_version="${VERSION_SHORT}.$((current_sequence + 1))"
if [[ "$next_version" != "1.103.312.4" || ! "$next_version" =~ $standard_numeric_build ]]; then
  echo 'successive corrected TailDNS releases are not automatically comparable' >&2
  exit 1
fi

if ! grep -Fq 'test "$TAILDNS_VERSION_NAME" = "${VERSION_SHORT}.${release_sequence}"' .github/workflows/fork-release.yml; then
  echo 'Release workflow does not validate the TailDNS version name.' >&2
  exit 1
fi

for number in 1 91 100 256 1000; do
  name="$(printf '%s\n' "$sample" | bash scripts/append-taildns-version.sh "$number" 1.103.312 | tail -n 1)"
  if [[ "$name" != "TAILDNS_VERSION_NAME=\"1.103.312.$number\"" ]]; then
    echo "Release number $number was written as $name" >&2
    exit 1
  fi
done

# Run the workflow's own tag check and predecessor lookup, not copies of them.
tag_check="$(grep -F '[[ "$GITHUB_REF_NAME" =~ ' .github/workflows/fork-release.yml)"
tag_accepted() {
  local GITHUB_REF_NAME="$1"
  eval "$tag_check"
}
for tag in v1.103.312.1 v1.103.312.91 v1.103.312.100 v1.103.312.256 v1.103.312.1000 v1.104.0.1; do
  if ! tag_accepted "$tag"; then
    echo "Release workflow refuses $tag" >&2
    exit 1
  fi
done
for tag in v1.103.312 v1.103.312.0 v1.103.312.091 v1.103.312+91 v1.103.312-taildns.6 v1.103.312.91.1 1.103.312.91; do
  if tag_accepted "$tag"; then
    echo "Release workflow accepts $tag" >&2
    exit 1
  fi
done

if ! grep -Fq -- "- 'v[0-9]+.[0-9]+.[0-9]+.[0-9]+'" .github/workflows/fork-release.yml; then
  echo 'Release trigger does not match the four-part tag.' >&2
  exit 1
fi

release_order_block="$(sed -n '/published_tags="$(gh release list /,/mkdir previous/{/mkdir previous/d; p}' .github/workflows/fork-release.yml)"
if ! grep -Fq 'release_order_ok=' <<< "$release_order_block"; then
  echo 'Release workflow does not enforce release tag order.' >&2
  exit 1
fi
run_release_order() {
  local GITHUB_REPOSITORY=Darkaxt/TailDNS GITHUB_REF_NAME="$1"
  local gh_mode="$2"
  shift 2
  GITHUB_REPOSITORY="$GITHUB_REPOSITORY" GITHUB_REF_NAME="$GITHUB_REF_NAME" GH_MODE="$gh_mode" \
    RELEASE_ORDER_BLOCK="$release_order_block" \
    bash -euo pipefail -c '
      tags=("$@")
      gh() {
        if [[ "$GH_MODE" == "fail" ]]; then
          echo "gh: simulated API failure" >&2
          return 1
        fi
        [[ "${#tags[@]}" -eq 0 ]] || printf "%s\n" "${tags[@]}"
      }
      eval "$RELEASE_ORDER_BLOCK
fi"
      printf "previous=%s\n" "${previous_tag:-none}"
    ' _ "$@"
}
expect_order_accept() {
  local tag="$1" expected_prev="$2"
  shift 2
  local out
  if ! out="$(run_release_order "$tag" ok "$@" 2>&1)"; then
    echo "Release order unexpectedly refused $tag against [$*]: $out" >&2
    exit 1
  fi
  local got_prev="${out##*previous=}"
  echo "accept $tag (previous ${got_prev}): ok"
  if [[ "$got_prev" != "$expected_prev" ]]; then
    echo "Expected predecessor $expected_prev for $tag, got $got_prev" >&2
    exit 1
  fi
}
expect_order_refuse() {
  local tag="$1" expected_prev="$2"
  shift 2
  local out
  if out="$(run_release_order "$tag" ok "$@" 2>&1)"; then
    echo "Release order unexpectedly accepted $tag against [$*]: $out" >&2
    exit 1
  fi
  if [[ "$out" != *"$tag"* || "$out" != *"$expected_prev"* ]]; then
    echo "Refusal message must name both $tag and $expected_prev, got: $out" >&2
    exit 1
  fi
  echo "refuse $tag (against $expected_prev): $out"
}

old_tags=(v1.103.312+90 v1.103.312+89 v1.103.312+9 v1.103.312-taildns.6)
expect_order_accept v1.103.312.1 none
expect_order_accept v1.103.312.1 none v1.103.312 v1.103.312.0 windows-v1.107.0+91
expect_order_accept v1.103.312.91 v1.103.312+90 "${old_tags[@]}"
expect_order_accept v1.103.312.91 v1.103.312+90 v1.103.312.91 "${old_tags[@]}"
expect_order_accept v1.103.312.100 v1.103.312.99 v1.103.312.99 "${old_tags[@]}"
expect_order_accept v1.103.312.101 v1.103.312.100 v1.103.312.99 v1.103.312.100 "${old_tags[@]}"
expect_order_accept v1.103.312.1000 v1.103.312.999 v1.103.312.256 v1.103.312.999
expect_order_accept v1.103.312.1001 v1.103.312.1000 v1.103.312.999 v1.103.312.1000
expect_order_accept v1.104.0.1 v1.103.312.96 v1.103.312.96 "${old_tags[@]}"

expect_order_refuse v1.103.312.19 v1.103.312+90 "${old_tags[@]}"
expect_order_refuse v1.103.312.90 v1.103.312+90 "${old_tags[@]}"
expect_order_refuse v1.103.312.96 v1.104.0.1 v1.104.0.1 v1.103.312.95 "${old_tags[@]}"

if run_release_order v1.103.312.91 fail "${old_tags[@]}" >/dev/null 2>&1; then
  echo 'Release order check did not fail when gh release list failed.' >&2
  exit 1
fi
echo 'gh release list failure: refused'

if ! grep -Fq '[[ "$VERSION_LONG" =~ ^[0-9]+\.[0-9]+\.[0-9]+-t[0-9a-f]{6,}-g[0-9a-f]{6,}$ ]]' .github/workflows/fork-release.yml; then
  echo 'Release workflow does not reject a malformed Go runtime version.' >&2
  exit 1
fi

if ! grep -Fq 'windows_ldflags="$(bash version-ldflags.sh)"' .github/workflows/fork-release.yml; then
  echo 'Release workflow does not derive Windows linker stamps from the validated release version.' >&2
  exit 1
fi

package_step="$(sed -n '/- name: Package exact Windows client upgrade/,/- name: Preserve inert release inputs for isolated signing/p' .github/workflows/fork-release.yml)"
if ! grep -Fq 'go_cmd="$GITHUB_WORKSPACE/tool/go"' <<< "$package_step"; then
  echo 'Windows packaging does not invoke the repository Go wrapper directly.' >&2
  exit 1
fi

if grep -Fq 'go env GOROOT' <<< "$package_step"; then
  echo 'Windows packaging still depends on the unreliable wrapped GOROOT lookup.' >&2
  exit 1
fi

if [[ "$(grep -Fc '"$go_cmd" build' <<< "$package_step")" -ne 1 ]]; then
  echo 'Windows packaging does not build all executables in one Go invocation.' >&2
  exit 1
fi

if ! grep -Fq './cmd/taildns ./cmd/tailscaled ./cmd/tailscale' <<< "$package_step"; then
  echo 'The single Windows build does not include every required command.' >&2
  exit 1
fi

if ! grep -Fq 'mv release-input/windows/tailscaled.exe release-input/windows/taildnsd.exe' <<< "$package_step"; then
  echo 'Windows packaging does not rename the daemon to the TailDNS package name.' >&2
  exit 1
fi

if grep -Fq 'go version -m' <<< "$package_step"; then
  echo 'Windows packaging still relies on Go metadata that omits linker stamp values.' >&2
  exit 1
fi

if [[ "$(grep -Fc -- '-ldflags "$windows_ldflags"' <<< "$package_step")" -ne 1 ]]; then
  echo 'The single Windows build does not apply the validated linker stamps.' >&2
  exit 1
fi

if ! grep -Fq 'for expected in "$VERSION_LONG" "$VERSION_SHORT" "$VERSION_GIT_HASH" "$VERSION_EXTRA_HASH"' <<< "$package_step" ||
   ! grep -Fq 'grep -Fqa -- "$expected" "$GITHUB_WORKSPACE/release-input/windows/$binary"' <<< "$package_step"; then
  echo 'Release workflow does not verify every embedded Windows version stamp.' >&2
  exit 1
fi

if ! grep -Fq 'release_sequence:' .github/workflows/fork-build.yml ||
   ! grep -Fq 'echo "TAILDNS_RELEASE_SEQUENCE=$RELEASE_SEQUENCE" >> "$GITHUB_ENV"' .github/workflows/fork-build.yml; then
  echo 'Validation workflow cannot exercise release-version stamping.' >&2
  exit 1
fi

if printf '%s\n' "$sample" | bash scripts/append-taildns-version.sh 0 1.103.312 >/dev/null 2>&1; then
  echo 'zero release sequence was accepted' >&2
  exit 1
fi

if printf '%s\n' "$sample" | bash scripts/append-taildns-version.sh invalid 1.103.312 >/dev/null 2>&1; then
  echo 'non-numeric release sequence was accepted' >&2
  exit 1
fi

if printf '%s\n' "$sample" | bash scripts/append-taildns-version.sh 3 invalid >/dev/null 2>&1; then
  echo 'non-numeric frozen upstream version was accepted' >&2
  exit 1
fi

echo 'TailDNS release version contract passed.'
