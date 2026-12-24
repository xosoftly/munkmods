# Cloud build pipeline

## What this does

The repository now has a GitHub Actions workflow at `.github/workflows/build-mod.yml`.
It compiles `src/MunkMods.csproj` on a hosted Ubuntu runner using the .NET 6 SDK and uploads
`MunkMods.dll` as the `munkmods-api-smoke-test` artifact.

The class library uses the official `LavaGang.MelonLoader` 0.7.3 NuGet package as a
compile-time reference for the basic `MelonMod` API. The official MelonLoader
documentation specifies a .NET 6 class library for IL2CPP mods and uses
`MelonMod` plus a `MelonInfo` assembly attribute for the entry point.

## What this does not prove

- It does **not** prove the official MelonLoader 0.7.3 API assembly is binary-compatible
  with the Android LemonLoader runtime installed on Quest.
- It does **not** build or patch an APK.
- It does **not** generate Unity 6.0.54f1 Android ARM64 native dependencies or Munk IL2CPP
  proxy/interoperability assemblies.
- It does **not** include the old Unity component in the build. That file is excluded until
  the correct Unity/XR reference assemblies are identified.
- The resulting DLL is a loader/API smoke-test artifact, **not an install-ready Munk mod**.

## Why the build is split this way

The game uses IL2CPP, so the build needs references appropriate to the specific runtime.
The supplied decompiler export does not contain a normal Unity managed-assembly folder or a
complete Unity project. Creating fake Unity references would make a DLL that compiles but
may fail at runtime. The current project therefore validates the remote C# build path
without pretending those missing references have been solved.

## Next gate

Before attaching the wrist menu, verify the LemonLoader Android fork/version and obtain
the correct compile-time references for its loader API plus Munk's Unity 6.0.54f1 XR runtime.
Only then should the source project include Unity-dependent code and produce a candidate
Quest mod DLL.
