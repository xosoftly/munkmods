# Unity wrist-menu prototype

This folder contains the first native Unity C# implementation of the Munk Mods menu shell.

## Controls in this prototype

- Left controller Y (Unity XR secondaryButton): show or hide the wrist panel.
- Right thumbstick up/down: select a row.
- Right controller A (Unity XR primaryButton): toggle the selected row's displayed state.

The panel follows the left controller's tracked pose and uses Unity primitives and TextMesh rather than an HTML/WebView.

## Important status

This is source code for a Unity component. It is not a built APK and is not yet loaded into Munk. A compatible Quest-side Android/IL2CPP mod loader or injection route must be verified before this component can run. The decompiler export contains reconstructed declarations, not a complete original Unity project.

The three feature switches currently change only their menu state. They do not alter Munk gameplay. Platforms, flight, and invincibility need separate feasibility checks and must not be described as functional until tested in-game. Server-authoritative movement or health cannot be assumed to be changeable by a client-only mod.

## Source target

The component uses UnityEngine and UnityEngine.XR APIs. Compile only against the exact Unity/Android runtime assemblies and loader target selected for the Munk build. No decompiled game files or proprietary assets are included here.
