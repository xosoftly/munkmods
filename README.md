# MunkMods

Client-side modding project for Munk on Meta Quest 2 (standalone Android).

## Current status

**Source prototype; not install-ready.** The original Munk 0.1.0 APK has now been inspected and its package, Unity runtime, IL2CPP metadata, and relevant input declarations have been recorded. The LemonLoader entry point and wrist-menu component are source code only: they have not been successfully compiled or loaded in Munk. No installable mod APK or compiled mod DLL exists.

## Goals

- A wrist-mounted, purple mod menu inspired by the supplied reference image.
- Toggle the menu with the Quest 2 left-controller Y button.
- Provide separate toggles for individual client-side features.
- Keep the mod runtime local to the Quest APK; do not require a dedicated modded server.

## Planned features

- Menu framework and controller input
- Platforms (subject to local physics and networking behavior)
- Flight (subject to movement replication and server validation)
- Invincibility (only possible if the relevant damage/health behavior is controlled client-side)

## Technical notes

See [the original APK reconnaissance](docs/reconnaissance.md), [the implementation plan](docs/implementation-plan.md), [the loader compatibility audit](docs/loader-compatibility-audit.md), [the cloud build notes](docs/cloud-build.md), and [the current build status](docs/build-status.md). The read-only [APK audit script](tools/audit-original-apk.py) checks the original APK structure and extracts a small set of IL2CPP declarations without modifying the package.

## Important limitations

Munk is an IL2CPP Unity Android application. The original APK contains native IL2CPP code and metadata, not the original managed C# DLLs or a rebuildable Unity project. The exact Unity runtime is 6000.0.54f1; a compatible Quest/Android IL2CPP loading approach and matching runtime interop dependencies must be established before a working in-game menu can be built or installed.

The serialized XR Input System data contains a generic secondaryButton binding for an action named Jump. The left-controller secondaryButton is the intended Y-button candidate for the menu, but the game's binding may overlap and must be tested in Quest mode. Client-side UI can be local, but it cannot guarantee changes to server-authoritative state. No anti-cheat bypass or server-side modification is part of this project.
