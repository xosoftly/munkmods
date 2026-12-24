# APK reconnaissance

## Source and integrity

The original installable MUNK 0.1.0.apk was supplied for this audit on 2026-12-23. It is not included in this repository.

- File size: 106,149,564 bytes
- SHA-256: 0cc6b810c360b876d670c7b4cd582cd00e926a65e892fe3b0170a0895b64de39
- ZIP entries: 573
- The container includes AndroidManifest.xml, classes.dex, resources.arsc, Unity data, and native libraries. This confirms that the supplied file is the original APK container, unlike the earlier decompiler export.
- The package includes 16 ARM64 native libraries, including libil2cpp.so and libunity.so.

## Android and Unity target

- Package: com.sandboxvr.school
- App version: 0.1.0 (versionCode 5)
- Minimum Android SDK: 32
- Target Android SDK: 34
- Unity activity: com.unity3d.player.UnityPlayerGameActivity
- ABI: arm64-v8a
- Scripting backend: IL2CPP
- Unity runtime: 6000.0.54f1, independently found in both libunity.so and libil2cpp.so

The APK contains assets/bin/Data/Managed/Metadata/global-metadata.dat (15,672,332 bytes). Its IL2CPP metadata magic is 0xFAB11BAF and its metadata version is 31. ScriptingAssemblies.json lists 142 assembly names, including SchoolVR.dll, Assembly-CSharp.dll, Unity.InputSystem.dll, Unity.Netcode.Runtime.dll, and UnityEngine.XRModule.dll. Those entries are assembly identity names; the original APK does not contain those managed DLL files as a normal managed-assembly directory. The game logic is compiled into native IL2CPP code.

## Relevant SchoolVR declarations

The version-31 metadata was inspected directly from the original APK. The SchoolVR.dll image contains 226 type definitions. The declarations relevant to the menu investigation include:

- SchoolVR.VRInput: fields hands and PretendHeadset; methods include Read.
- Nested SchoolVR.VRInput.Hand: fields position, aim, lean, grip, trigger, menu, a, stick, and thumb.
- SchoolVR.HandInput: fields tracked, position, rotation, grip, trigger, menu, a, thumb, and stick.
- SchoolVR.LocalRig: includes a hands field and a flight field. The field declaration alone does not establish how flight is controlled or whether it is client-authoritative.
- SchoolVR.Flight: a type exists, but metadata declarations alone do not establish a safe or compatible runtime call path.

Neither HandInput nor the nested VRInput.Hand declaration has a field named y. This does not prove that the Y control is unavailable: it may be translated by the Input System or XR provider. Do not treat thumb as the Y button.

## Input System asset finding

The original Unity data contains a serialized XR Input System binding block in globalgamemanagers.assets.split5. It includes the action name Jump beside the generic control path <XRController>/secondaryButton and the XR control group. Other adjacent XR bindings include Primary2DAxis for Move and PrimaryAction for Attack.

This is useful evidence, but the binding path is generic: it does not specify left or right controller. On Quest, left-controller secondaryButton is the Y control, so the menu's current left-hand secondaryButton polling is a plausible mapping. However, the same generic XR binding is associated with Jump in the serialized action data. Whether Munk activates that action from the left controller in its Quest mode, and whether opening the menu would also trigger Jump, still needs a headset test. The metadata and serialized strings do not prove the action map is active in the runtime gameplay path.

## What the APK provides — and what it does not

The original APK provides the real Android package, native IL2CPP binary, metadata, resources, and app assets. It is enough to verify the target runtime and recover type/field/method declarations.

It does not provide the original Unity project, original managed C# source, or ordinary managed game assemblies suitable as direct compiler references. The metadata records declarations; method implementations are compiled into libil2cpp.so. Recovering declarations is not the same as reconstructing reliable source code or generated LemonLoader interop assemblies.

The earlier decompiler ZIP remains useful only as a source of reconstructed declarations and dummy Unity reference assemblies for compile-time experimentation. It is not the original APK and must not be used as a replacement install package.

## Reproducible audit

Run the read-only audit script against a local copy of the original APK:

    python tools/audit-original-apk.py "MUNK 0.1.0.apk"

The script validates the APK container, confirms the version-31 metadata layout and Unity version markers, and prints the selected SchoolVR declarations. It does not modify or extract the APK.

## Next investigation

1. Verify a LemonLoader Android/Quest build and exact Unity dependency/interop set for Unity 6000.0.54f1.
2. Test whether Munk's XR Jump binding is active on the left controller in Quest mode and whether the menu can use Y without also triggering Jump.
3. Establish a menu-only load test on a disposable copy of the game before implementing gameplay toggles.
4. Test local presentation separately from multiplayer behavior; client-side code cannot assume that movement, collision, or health changes are authoritative.
