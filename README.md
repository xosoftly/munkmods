# MunkMods

Client-side modding project for Munk on Meta Quest 2 (standalone Android).

## Current status

**Research / bootstrap stage.** The supplied decompilation has been inspected for platform and runtime clues. A working APK patch or mod loader has not yet been produced.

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

See [the APK reconnaissance notes](docs/reconnaissance.md) and [the implementation plan](docs/implementation-plan.md).

## Important limitations

Munk is an IL2CPP Unity Android application. Decompiled declarations are not the original Unity project or original C# source. A compatible Quest/Android IL2CPP injection or patching approach must be established before feature code can be compiled into a working APK.

Client-side UI can be local, but it cannot guarantee changes to server-authoritative state. No anti-cheat bypass or server-side modification is part of this project.
