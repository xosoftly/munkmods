# MunkMods

Client-side modding project for Munk on Meta Quest 2 (standalone Android).

## Current status

**Source implementation stage.** The branch now contains a LemonLoader entry point and an IL2CPP-injected wrist-menu component. The component is wired to the scene lifecycle, but it has not been compiled or loaded in Munk. No installable APK has been produced.

## Goals

- A wrist-mounted, purple mod menu inspired by the supplied reference image.
- Toggle the menu with the Quest 2 **Y** button.
- Provide separate toggles for individual client-side features.
- Keep the mod runtime local to the Quest APK; do not require a dedicated modded server.

## Planned features

- Menu framework and controller input
- Platforms (subject to local physics and networking behavior)
- Flight (subject to movement replication and server validation)
- Invincibility (only possible if the relevant damage/health behavior is controlled client-side)

## Technical notes

See [the APK reconnaissance notes](docs/reconnaissance.md), [the implementation plan](docs/implementation-plan.md), [the loader compatibility audit](docs/loader-compatibility-audit.md), [the cloud build notes](docs/cloud-build.md), and [the current build status](docs/build-status.md).

## Important limitations

Munk is an IL2CPP Unity Android application. Decompiled declarations are not the original Unity project or original C# source. A compatible Quest/Android IL2CPP loading approach and exact Unity 6.0.54f1 references must be established before a working in-game menu can be built or installed.

Client-side UI can be local, but it cannot guarantee changes to server-authoritative state. No anti-cheat bypass or server-side modification is part of this project.
