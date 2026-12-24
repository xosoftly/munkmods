# APK reconnaissance

Source archive: MUNK 0.1.0.apk_Decompiler.com.zip (used as a local development reference; the archive itself is not copied into this repository).

## Confirmed from the archive

- Android package: com.sandboxvr.school
- App version: 0.1.0 (versionCode 5)
- Android min SDK: 32; target SDK: 34
- Unity version metadata: 6000.0.51f1 and 6000.0.54f1 were detected in exported assets
- Scripting backend: IL2CPP
- Native ABI present: arm64-v8a
- Unity Android activity: com.unity3d.player.UnityPlayerGameActivity
- The decompiler output includes dummy IL2CPP assemblies and reconstructed declarations, not a rebuildable original Unity project.

## Useful recovered declarations

The exported SchoolVR declarations include:

- SchoolVR.VRInput: input abstraction with a Read(int hand) method and per-hand InputActions for position, aim, lean, grip, trigger, menu, A, stick, and thumb.
- SchoolVR.HandInput: tracked state, pose, grip, trigger, menu, A, thumb, and stick fields.
- SchoolVR.LocalRig: local player rig and hand state.
- SchoolVR.MonkeyAvatar: avatar presentation.
- SchoolVR.NetPlayer: network player state, including health-related fields.
- SchoolVR.Flight: an existing gameplay type named Flight; it is not evidence that arbitrary player flight can be enabled by a client mod.

The recovered HandInput declaration does not expose a dedicated Y field. The VRInput InputAction declarations show an input abstraction, but the actual Quest binding for Y still needs to be confirmed from the input action setup and runtime behavior. Do not assume the thumb field maps to Y.

## What this does and does not prove

The app uses Unity IL2CPP and has a Unity Input System abstraction. This is enough to guide further investigation, but not enough to safely implement a working runtime hook.

The decompiler notes that some Android method reconstructions failed and that reconstructed C# method bodies are approximate. The declarations and offsets are useful for navigation, not a supported source-level API.

## Next investigation

1. Identify the Quest left-controller secondary button binding (Y) in the recovered Input System assets or runtime action setup.
2. Determine whether a Quest-compatible Android IL2CPP mod loader/injection route is compatible with this exact Unity build and app packaging.
3. Inspect local rig and gameplay behavior to distinguish locally rendered effects from state replicated or validated by the server.
4. Establish a minimal menu-only proof of concept before implementing gameplay toggles.
