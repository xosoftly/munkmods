# Quest / IL2CPP loader compatibility audit

Audit date: 2026-12-23

## Munk target facts from the supplied decompiler export

- Android package: `com.sandboxvr.school`
- App version: `0.1.0` (versionCode 5)
- ABI present: `arm64-v8a`
- Runtime version confirmed from both `libunity.so` and `libil2cpp.so`: `6000.0.54f1` (the earlier `6000.0.51f1` string is not the authoritative runtime marker)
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

The LemonLoader AndroidNativeLibraries repository contains ARM/ARM64 Unity native-library ZIPs for Unity 6000.0.0 through 6000.0.17. It does not contain an exact entry for Munk's confirmed runtime version, `6000.0.54f1`.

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
1. No exact Unity 6000.0.54f1 native-library package was found in LemonLoader's published AndroidNativeLibraries repository.
2. The current public MelonLoader project still labels Android / Quest support work in progress. LemonLoader has Android-specific work, but we have not verified a published loader + dependency combination against Unity 6000.0.54f1.
3. No public report or test was found for package `com.sandboxvr.school` or Munk 0.1.0 under LemonLoader.
4. The current `WristMenu.cs` is a Unity MonoBehaviour prototype. It is not yet a complete LemonLoader `MelonMod` entry assembly, and has not been compiled against generated Munk interop assemblies.
5. The Y-button mapping should be confirmed against Munk's own `SchoolVR.VRInput` / Input System actions at runtime. Unity XR's `secondaryButton` is a candidate mapping, not yet verified in Munk.

## Mod API and cloud build verification

The LemonLoader fork's public source was inspected after the original audit:

- `LemonLoader/MelonLoader`, branch `0.6.X`, contains the expected `MelonMod` base class.
- Branch `0.7.0` contains `MelonLoader/Melons/MelonBase.cs`, which exposes the public `OnInitializeMelon`, `OnUpdate`, and `LoggerInstance` members used by a standard mod entry point.
- The same branch's `MelonLoader/MelonLoader.csproj` targets `net35;net6` and declares package ID `LavaGang.MelonLoader`.
- The upstream NuGet package `LavaGang.MelonLoader` 0.6.5 provides a `net6.0` target and no package dependencies. The source project is pinned to that API baseline.

This narrows the source-level API uncertainty, but it does **not** prove that the upstream package assembly has the same binary identity or implementation as the LemonLoader Android runtime. The cloud workflow is a compile smoke test only. It cannot prove the mod loads in Munk until the exact runtime pairing is tested on Quest.

Source references:
- https://github.com/LemonLoader/MelonLoader/blob/0.6.X/MelonLoader/Melons/MelonMod.cs
- https://github.com/LemonLoader/MelonLoader/blob/0.7.0/MelonLoader/Melons/MelonBase.cs
- https://github.com/LemonLoader/MelonLoader/blob/0.7.0/MelonLoader/MelonLoader.csproj
- https://www.nuget.org/packages/LavaGang.MelonLoader/0.6.5

## Next safe engineering steps

1. Preserve a clean original APK and game data backup before any loader experiment.
2. Obtain or generate the exact Unity 6000.0.54f1 Android ARM64 dependency set, then confirm which LemonLoader build can consume it.
3. If the exact Unity native dependencies are missing, generate them with the loader project's documented dependency-generation tooling or request maintainer confirmation. The generator workflow requires a matching Unity installation/build environment; it is not something HTML/StackBlitz can compile. Do not substitute 6000.0.17 or another nearby version, and do not redistribute Unity binaries in this repository.
4. Only after the loader successfully initializes on a disposable copy should the menu be converted into a loader entry point and compiled against the generated Munk interop assemblies.
5. Test a menu-only proof of concept first. Do not implement gameplay-changing toggles until their local/client-only behavior and multiplayer consequences are understood.

## Scope

Client-side only. No server changes, anti-cheat bypass, or detection-evasion work. The three feature labels in the menu are placeholders until each feature is independently proven to work.
