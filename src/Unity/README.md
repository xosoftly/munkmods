# Unity wrist-menu component

This is the native Unity C# menu component used by the MunkMods LemonLoader entry point.

## Controls

- Left controller Y: open / close the menu (Unity XR `secondaryButton` on the left hand).
- Right thumbstick up/down: select a row.
- Right controller A: toggle the selected row's displayed state.

The menu is a purple / dark wrist panel that follows the left controller pose. It is created as an IL2CPP-injected `MonoBehaviour` using `[RegisterTypeInIl2Cpp]` and its required `IntPtr` constructor. `MunkModsMod` adds it after the first Unity scene is loaded.

## Feature status

The three rows — Platforms, Invincibility, and Fly — are UI placeholders. Toggling them changes only the labels. No movement, health, collision, or network state is modified by this component.

## Building the menu-enabled DLL

1. Use `tools/extract-unity-refs.py` with the supplied decompiler ZIP to extract the four compile-time Unity reference assemblies into `lib/`.
2. Build `src/MunkMods.csproj` with `-p:BuildWristMenu=true`.
3. Do not include the extracted dummy DLLs in a mod folder, APK, or Quest installation.

These are decompiler dummy assemblies, not runtime libraries or generated LemonLoader interop assemblies. A successful compile against them is not a proof of runtime compatibility.

## Important status

This is source code, not a compiled mod DLL or APK. The Munk app's exact Unity runtime is 6000.0.54f1 and its Android ARM64 native-dependency package is not present in the reviewed LemonLoader library archive. The target game must not be patched or installed with a guessed dependency package.
