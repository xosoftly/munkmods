# Quest / IL2CPP loader compatibility audit

Audit date: 2026-12-23

## Munk target facts verified from the original APK

The original installable MUNK 0.1.0.apk was supplied and inspected. Its SHA-256 is 0cc6b810c360b876d670c7b4cd582cd00e926a65e892fe3b0170a0895b64de39.

- Android package: com.sandboxvr.school
- App version: 0.1.0 (versionCode 5)
- Minimum Android SDK: 32; target SDK: 34
- ABI present: arm64-v8a
- Runtime version confirmed independently from libunity.so and libil2cpp.so: 6000.0.54f1
- Scripting backend: IL2CPP
- Android activity: com.unity3d.player.UnityPlayerGameActivity
- IL2CPP metadata version: 31

The original APK includes classes.dex, resources.arsc, native ARM64 libraries, and its Unity data. It is a real APK container. It is still not a Unity project or original managed C# source tree.

## Loader candidates reviewed

### Official MelonLoader (LavaGang)

The main MelonLoader README marks Android / Oculus Quest support as work in progress. It is not a supported desktop-style install for this target.

Reference: https://github.com/LavaGang/MelonLoader

### LemonLoader (Android / Quest fork)

The LemonLoader organization maintains an Android fork of MelonLoader and an APK patching installer. The repository's published release list reviewed for this audit exposes LemonLoader 0.6.5.1 (installer APK and Windows installer). The Android fork has development branches, including 0.6.X and 0.7.0, but a development branch is not the same as a published, tested release.

References:
- https://github.com/LemonLoader/MelonLoader
- https://github.com/LemonLoader/MelonLoader/releases
- https://github.com/LemonLoader/MelonLoaderInstaller

### Unity Android native libraries

The LemonLoader AndroidNativeLibraries repository reviewed for this audit contains ARM/ARM64 Unity native-library ZIPs for Unity 6000.0.0 through 6000.0.17. It does not contain an exact entry for Munk's confirmed runtime version, 6000.0.54f1.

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
1. No exact Unity 6000.0.54f1 native-library package was found in the reviewed LemonLoader AndroidNativeLibraries repository.
2. The public MelonLoader project marks Android / Quest support as work in progress. LemonLoader has Android-specific work, but no published loader + dependency combination has been verified against Unity 6000.0.54f1 for this app.
3. No public report or test was found for package com.sandboxvr.school or Munk 0.1.0 under LemonLoader.
4. The current menu source has a MelonMod entry point and an IL2CPP-injected MonoBehaviour, but it has not been compiled against generated Munk interop assemblies or loaded on Quest.
5. The metadata exposes Munk's VRInput.Hand and HandInput field declarations, but neither has a dedicated y field. The serialized XR action data contains a generic <XRController>/secondaryButton binding associated with Jump; it does not identify a controller side or prove that the action is active in Quest gameplay. The menu's left Y mapping is plausible but may overlap with Jump and needs a headset test.

## Mod API and cloud build verification

The LemonLoader fork's public source was inspected after the original audit:

- LemonLoader/MelonLoader, branch 0.6.X, contains the expected MelonMod base class.
- Branch 0.7.0 contains MelonLoader/Melons/MelonBase.cs, which exposes the public OnInitializeMelon, OnUpdate, and LoggerInstance members used by a standard mod entry point.
- The same branch's MelonLoader/MelonLoader.csproj targets net35;net6 and declares package ID LavaGang.MelonLoader.
- The upstream NuGet package LavaGang.MelonLoader 0.6.5 provides a net6.0 target and no package dependencies. The source project is pinned to that API baseline.

This narrows the source-level API uncertainty, but it does not prove that the upstream package assembly has the same binary identity or implementation as the Android LemonLoader runtime. The cloud workflow is a compile smoke test only. It cannot prove the mod loads in Munk until the exact runtime pairing is tested on Quest.

Source references:
- https://github.com/LemonLoader/MelonLoader/blob/0.6.X/MelonLoader/Melons/MelonMod.cs
- https://github.com/LemonLoader/MelonLoader/blob/0.7.0/MelonLoader/Melons/MelonBase.cs
- https://github.com/LemonLoader/MelonLoader/blob/0.7.0/MelonLoader/MelonLoader.csproj
- https://www.nuget.org/packages/LavaGang.MelonLoader/0.6.5

## Next safe engineering steps

1. Preserve the supplied original APK as a clean backup; do not replace it with a rebuilt export.
2. Obtain or generate the exact Unity 6000.0.54f1 Android ARM64 dependency set, then confirm which LemonLoader build can consume it.
3. If the exact Unity native dependencies are missing, generate them with the loader project's documented dependency-generation tooling or request maintainer confirmation. The generator workflow requires a matching Unity installation/build environment. Do not substitute 6000.0.17 or another nearby version, and do not redistribute Unity binaries in this repository.
4. Generate the correct Munk IL2CPP interop assemblies and verify the loader initializes on a disposable copy before building the menu-enabled mod.
5. Confirm the Y-button mapping and test a menu-only proof of concept on Quest before implementing gameplay-changing toggles.

## Scope

Client-side only. No server changes, anti-cheat bypass, or detection-evasion work. The three feature labels in the menu are placeholders until each feature is independently proven to work.
