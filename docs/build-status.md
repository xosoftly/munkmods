# Build status — 2026-12-23

## Result

**No installable Munk mod APK or compiled mod DLL has been produced.** The original APK is now available and has been audited, but the source implementation has not been successfully compiled or tested in Munk on Quest 2. Do not install an APK or DLL labelled as a finished mod from this project.

## Work completed

- Inspected the original APK container and recorded its SHA-256, Android package metadata, ABI, Unity runtime, and IL2CPP metadata version.
- Parsed selected SchoolVR type declarations directly from the original global-metadata.dat.
- Inspected serialized XR Input System binding strings in the original Unity data.
- Added tools/audit-original-apk.py, a read-only standard-library Python audit script.
- Added a MelonMod entry point.
- Converted WristMenu into a [RegisterTypeInIl2Cpp] component with its required IntPtr constructor.
- Added scene-lifecycle logic to attach the component only after Unity loads a scene.
- Added a script to extract four Unity dummy reference assemblies from the earlier decompiler ZIP for compile-time use only.
- Added an optional BuildWristMenu=true project path that references those local dummy assemblies.
- Added GitHub Actions build and runner-diagnostic workflows.
- Disabled colliders on the visual menu panel and rows.

## Original APK verification

The audited APK is MUNK 0.1.0.apk, 106,149,564 bytes, SHA-256:

    0cc6b810c360b876d670c7b4cd582cd00e926a65e892fe3b0170a0895b64de39

It contains the original Android package entries, ARM64 native libraries, libil2cpp.so, libunity.so, and IL2CPP metadata version 31. Both Unity native libraries contain the exact runtime marker 6000.0.54f1. The original APK prerequisite is therefore met.

## Build verification

The local execution environment does not have the .NET SDK, Android SDK, Gradle, Apktool, AAPT, ADB, apksigner, or zipalign.

The latest observed GitHub Actions build run on this branch is [run 9](https://github.com/xosoftly/munkmods/actions/runs/51496025882). GitHub marks the job as failed, but the job response exposes no step results or logs, and no build artifact was returned. The earlier runs 7 and 8 also failed without step output. No successful DLL or APK build is confirmed.

## Remaining blockers

1. **Loader/runtime compatibility:** no LemonLoader + Unity dependency combination has been verified against Munk's exact Unity version, 6000.0.54f1.
2. **Generated game interop:** the original APK contains IL2CPP metadata and native code, not managed C# DLLs. Dummy assemblies from the decompiler export are compile-time stubs, not the generated runtime interop assemblies required for a real mod.
3. **Build path:** the GitHub-hosted build has not produced a verified artifact. The APK packaging/signing pipeline is also not configured or tested.
4. **Quest test:** no menu component has been loaded in Munk on physical Quest hardware. The game's serialized XR data binds generic secondaryButton to Jump; whether the left Y button triggers that action in Quest mode is unresolved.

## Feature scope

The wrist menu displays Platforms, Invincibility, and Fly. Those switches currently change only their displayed ON/OFF state. They do not change movement, collision, health, or networking. No client-side gameplay effect has been implemented or verified.

## Next gate

Do not patch or re-sign the game APK using a guessed Unity dependency package. First establish an exact compatible LemonLoader runtime and matching generated IL2CPP interop for 6000.0.54f1. Then build and test a menu-only proof of concept on a disposable copy of the game. Gameplay features remain separate feasibility investigations.
