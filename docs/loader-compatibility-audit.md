# Quest / IL2CPP loader compatibility audit

Audit date: 2026-12-23

## Munk target facts from the supplied decompiler export

- Android package: `com.sandboxvr.school`
- App version: `0.1.0` (versionCode 5)
- ABI present: `arm64-v8a`
- Unity versions detected in the export: `6000.0.51f1` and `6000.0.54f1`
- Scripting backend: IL2CPP
- Android activity: `com.unity3d.player.UnityPlayerGameActivity`

The export is reconstructed decompiler output, not a complete Unity project. These facts identify the target but do not prove loader compatibility.

## Loader candidates reviewed

### Official MelonLoader (LavaGang)

The main MelonLoader README marks Android / Oculus Quest support as work in progress. It is not a supported desktop-style install for this target.

Reference: https://github.com/LavaGang/MelonLoader

### LemonLoader (Android / Quest fork)

The LemonLoader organization maintains an Android fork of MelonLoader and an APK patching installer. The repository's published release list currently exposes LemonLoader 0.6.5.1 (installer APK and Windows installer). The Android fork has development branches, including 0.6.X and 0.7.0, but a development branch is not the same as a published, tested release.

References:
- https://github.com/LemonLoader/MelonLoader
- https://github.com/LemonLoader/MelonLoader/releases
- https://github.com/LemonLoader/MelonLoaderInstaller

### Unity Android native libraries

The LemonLoader AndroidNativeLibraries repository contains ARM/ARM64 Unity native-library ZIPs for Unity 6000.0.0 through 6000.0.17. It does not contain exact entries for Munk's detected 6000.0.51f1 or 6000.0.54f1 versions.

This matters because these native libraries are used by the installer / unstripping workflow. A nearby patch version must not be silently substituted and assumed compatible.

Reference: https://github.com/LemonLoader/AndroidNativeLibraries

## Current compatibility assessment

**Status: NOT VERIFIED — do not patch Munk's installed APK yet.**

Positive matches:
- Android / Quest target
- ARM64 ABI
- IL2CPP backend
- Unity 6000.0 family

Unresolved blockers:
1. No exact Unity 6000.0.51 or 6000.0.54 native-library package was found in LemonLoader's published AndroidNativeLibraries repository.
2. The latest published LemonLoader release visible in its release API is 0.6.5.1, while later development branches exist. The branch alone does not establish a stable installer/runtime pairing for this Munk build.
3. No public report or test was found for package `com.sandboxvr.school` or Munk 0.1.0 under LemonLoader.
4. The current `WristMenu.cs` is a Unity MonoBehaviour prototype. It is not yet a complete LemonLoader `MelonMod` entry assembly, and has not been compiled against generated Munk interop assemblies.
5. The Y-button mapping should be confirmed against Munk's own `SchoolVR.VRInput` / Input System actions at runtime. Unity XR's `secondaryButton` is a candidate mapping, not yet verified in Munk.

## Next safe engineering steps

1. Preserve a clean original APK and game data backup before any loader experiment.
2. Determine whether LemonLoader 0.6.X or its 0.7.0 development branch can process Unity 6000.0.51f1 / 6000.0.54f1 without substituting unrelated native libraries.
3. If the exact Unity native dependencies are missing, build/generate the correct dependencies using the loader project's documented tooling, or request confirmation from LemonLoader maintainers. Do not redistribute their binaries in this repository.
4. Only after the loader successfully initializes on a disposable copy should the menu be converted into a loader entry point and compiled against the generated Munk interop assemblies.
5. Test a menu-only proof of concept first. Do not implement gameplay-changing toggles until their local/client-only behavior and multiplayer consequences are understood.

## Scope

Client-side only. No server changes, anti-cheat bypass, or detection-evasion work. The three feature labels in the menu are placeholders until each feature is independently proven to work.
