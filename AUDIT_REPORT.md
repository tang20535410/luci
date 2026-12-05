# LuCI historical fork audit

Baseline: upstream openwrt/luci at 980e893ce57dab26e73be38712c1dc7e17f69af2 (February 2020). This is an unsupported historical snapshot, not a current production release.

## Implemented changes
- Legacy JSON-RPC request validation, safe method resolution, preservation of false results.
- Legacy RPC login cookie attributes aligned with core dispatcher behavior.
- Backport hostname and connection display escaping from upstream commits 5cbd79d7e31c0f0feaea2770bf102bbae7831e3c and 3c66c5b1651aa25afbff09bee45047da9a0ba43d; analogous Rosy theme correction.
- DDNS legacy RPC shell argument quoting, service name restriction, malformed numeric state handling, status and capability fixes, ACL JSON syntax correction.
- Repository-wide file inventory and pattern triage, limited historical secret scan, Lua RPC regression harness, and CI.

## Open acceptance items
- CI results must be checked for the exact proposed revision. A static pattern inventory is not a manual audit of every source file.
- CVE applicability and remaining upstream fixes must be reviewed against this exact snapshot; no claim of complete remediation.
- DDNS ACL privilege separation and helper script behavior require integration tests. Legacy RPC exports broad administrative functionality; do not expose it to untrusted networks.
- Historical secret matches require human classification; binary containers, obfuscated credentials and inaccessible refs are not comprehensively covered.
- Full OpenWrt SDK build requires an identified compatible release, target architecture, matching package feeds and toolchain. No firmware build or device test performed.
- Historical dependencies, CI image and package feeds are not modernized wholesale. Production users should migrate to a supported upstream OpenWrt release.
- No security certification, complete CVE closure or production acceptance is asserted.

## Attribution
Original copyright and licensing remain with upstream contributors. See LICENSE and NOTICE.
