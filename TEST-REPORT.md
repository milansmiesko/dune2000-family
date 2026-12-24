# Test report – LAN only, OpenRA release-20250330

**Test machine:** one MacBook Air (Apple M1, macOS 26.5.1). No Windows computer and no second physical device has been
used. Game tests: 2026-12-19 and 2026-12-20. Download checks: 2026-12-24.
"Same Mac" means several game processes with separate settings folders; it is **not** a test of a real network.

The Mac game tests used a copy of the *Dune 2000* app taken from the official disk image. On 2026-12-24 that copy was
compared file by file with the app in the official `OpenRA-release-20250330.dmg`: identical.

| Test | Status |
|---|---|
| Official Mac, Windows and source downloads: SHA-256 recorded from the official files | Verified |
| Mac app: `codesign`, Gatekeeper assessment (notarized Developer ID) | Verified |
| Apple Silicon launch, first run, Quick Install on an empty settings folder | Verified |
| Create a LAN game with *Advertise Online* off | Verified |
| Game listed under *Local Network*; *Direct IP* join | Same Mac only |
| Four clients in one lobby, teams, Ready, start | Same Mac only |
| 2v2 match over 5 minutes without desync; surrender shows matching results | Same Mac only |
| Four players against two computer opponents | Same Mac only |
| Keys and build order shown in the guides (F, F2, F3, F5, Q, H) | Verified in a running game |
| Intel Mac | **Not tested** |
| Windows: install, portable ZIP, launch, Quick Install, graphics, audio | **Not tested** |
| Windows SmartScreen and Firewall prompts (instructions rely on standard Windows behaviour) | **Not tested** |
| Second physical computer on the same Wi-Fi | **Not tested** |
| Phone hotspot; play with internet switched off; router client isolation | **Not tested** |
| Mac ↔ Windows match | **Not tested** |

Use [FYZICKY-TEST.md](FYZICKY-TEST.md) to run the missing tests and report the results in the issues.
