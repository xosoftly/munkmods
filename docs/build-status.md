# Build status — 2026-12-23

## Result

**No installable Munk APK or compiled mod DLL was produced.** The source implementation has been advanced, but it has not been compiled or tested in Munk on Quest 2. Do not install an APK or DLL labelled as a finished mod from this project.

## Work completed in the source branch

- Added a `MelonMod` entry point.
- Converted `WristMenu` into a `[RegisterTypeInIl2Cpp]` component with its required `IntPtr` constructor.
- Added scene-lifecycle logic to attach the component only after Unity loads a scene.
- Added a script to extract the four required Unity dummy reference assemblies from the supplied decompiler ZIP.
- Added an optional `BuildWristMenu=true` project path that references those local assemblies.
- Added GitHub Actions build and runner-diagnostic workflows.

## Build verification

The local build environment has Java and Python but no .NET SDK, Android SDK, Gradle, Apktool, AAPT, ADB, apksigner, or zipalign.

The GitHub Actions build jobs ended in failure before exposing any step output. The runner-only diagnostic workflow also failed before exposing steps, logs, or artifacts. Therefore no successful assembly or APK artifact exists.

## Why the supplied ZIP cannot be used as the APK

The supplied file is a decompiler export, not the original installable APK. It includes the decoded manifest, resource files, Unity assets, native ARM64 libraries, reconstructed Java/smali and IL2CPP dummy assemblies. It does not contain the original APK container, original DEX files, or compiled Android resource table. Reconstructing an installable application from this export would be an unverified rebuild, not a safe modification of the original game package.

## Runtime compatibility blocker

The actual Munk runtime is Unity `6000.0.54f1`, ARM64, IL2CPP. The reviewed LemonLoader Android native-library collection does not list an exact dependency package for Unity `6000.0.54f1`. The Unity dummy assemblies extracted by the helper script are compile-time placeholders; they are not the native dependency set or generated IL2CPP interop assemblies needed to load a real mod.

## Feature scope

The wrist menu currently displays the labels Platforms, Invincibility, and Fly. Those switches only change their displayed ON/OFF state. They do not change movement, collision, health, or networking. No client-side gameplay effect has been implemented or verified.

## Required prerequisites before an APK can be responsibly produced

1. The original installable Munk APK (or original split APK set / bundle) for the same game version, not only the decompiler export.
2. A LemonLoader build and Unity dependency/interop set confirmed for Unity `6000.0.54f1`, or maintainer confirmation that a specific combination is compatible.
3. A functioning build environment for the actual LemonLoader Android/Quest packaging pipeline.
4. A menu-only load test on a disposable copy of the game before feature implementation or wider distribution.
