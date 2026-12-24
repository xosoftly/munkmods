# Implementation plan

## Milestone 1 — Runtime feasibility

- Confirm a compatible standalone Quest 2 Android IL2CPP loading/patching method for Munk Unity 6000.0.54f1.
- Confirm how the app's Input System maps the Quest 2 Y button.
- Confirm APK signing, package update, and install behavior.
- Do not change the server or rely on server plugins.

**Exit condition:** a minimal, locally rendered test component can be loaded in the game without breaking startup.

## Milestone 2 — Menu shell

- Create a wrist-mounted panel with the reference image's purple/black styling.
- Add large, readable toggle rows and enabled/disabled states.
- Toggle visibility on a rising-edge Y-button press, with debounce so holding Y does not repeatedly toggle.
- Keep menu input separate from gameplay input while the menu is open.

## Milestone 3 — Feature modules

Each feature will implement a small lifecycle (Enable, Disable, Update) and report whether it is supported in the current runtime.

- **Platforms:** investigate local platform rendering and collision first; determine whether other players can see or interact with them.
- **Flight:** investigate whether local movement changes are accepted and replicated by the game. Do not assume a local transform change is authoritative.
- **Invincibility:** investigate where damage and health are decided. If the server owns the decision, a client-only toggle cannot reliably provide invincibility.

## Milestone 4 — Packaging and testing

- Build against the verified loader/runtime target.
- Repackage and sign a test APK.
- Test offline/local presentation separately from multiplayer behavior.
- Keep a clean original APK backup and document rollback steps.

## Current source progress

- The menu is now declared with `[RegisterTypeInIl2Cpp]` and the required `IntPtr` constructor.
- The loader entry point creates the menu host only after `OnSceneWasLoaded`.
- A script extracts the required Unity dummy reference assemblies from the decompiler ZIP for compile-time use only.
- The menu-enabled build is conditional on those local references; it has not been compiled or run on Quest.
- The available decompiler ZIP is not the original APK. It does not include the original APK container, `classes.dex`, or `resources.arsc`, so it cannot be used as a direct base for a safely rebuilt game APK.

## Constraints

- Client-side only; no dedicated server changes.
- No claim that a feature works until tested on Quest hardware.
- Do not include the full decompiled APK, proprietary game assets, or third-party binaries in this repository.
- No anti-cheat bypass or detection-evasion work.
