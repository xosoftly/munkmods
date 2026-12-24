# Unity wrist-menu component

This is the Unity C# menu component used by the MunkMods LemonLoader entry point.

## Controls

- Left controller Y: currently mapped to Unity XR secondaryButton on the left hand. This is a plausible Quest mapping, but it is not yet verified in Munk.
- Right thumbstick up/down: select a row.
- Right controller A: toggle the selected row's displayed state.

The original APK's serialized XR Input System data also contains a generic XR secondaryButton binding for an action named Jump. It does not identify which controller side activates that action. Test the left Y input in Quest mode before treating the menu mapping as final; it may overlap with the game's Jump action.

The menu is a purple / dark wrist panel that follows the left controller pose. It is created as an IL2CPP-injected MonoBehaviour using RegisterTypeInIl2Cpp and its required IntPtr constructor. MunkModsMod adds it after the first Unity scene is loaded. The panel and row primitives have their colliders disabled so the visual menu does not add world collision.

## Feature status

The three rows — Platforms, Invincibility, and Fly — are UI placeholders. Toggling them changes only the labels. No movement, health, collision, or network state is modified by this component.

## Building the menu-enabled DLL

1. Use tools/extract-unity-refs.py with the earlier decompiler ZIP to extract the four compile-time Unity dummy reference assemblies into lib/.
2. Build src/MunkMods.csproj with BuildWristMenu=true.
3. Do not include the extracted dummy DLLs in a mod folder, APK, or Quest installation.

The original APK contains IL2CPP native code and metadata, not the Unity managed reference DLLs. The decompiler's dummy assemblies are only compile-time placeholders; they are not runtime libraries or generated LemonLoader interop assemblies. A successful compile against them is not proof of runtime compatibility.

## Important status

This is source code, not a compiled mod DLL or APK. The Munk app's exact Unity runtime is 6000.0.54f1. An exact matching Android ARM64 native-dependency package and generated game interop set have not been verified. Do not patch or install the target game using a guessed dependency package.
