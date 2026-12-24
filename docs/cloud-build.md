# Cloud build pipeline

## What this does

The repository has a GitHub Actions workflow at `.github/workflows/build-mod.yml`.
It attempts to compile `src/MunkMods.csproj` with the .NET 6 SDK and upload
`MunkMods.dll` as the `munkmods-api-smoke-test` artifact.

The workflow currently uses `windows-latest` as a diagnostic alternative after
repeated `ubuntu-latest` jobs failed before any step ran. This is a compile-only
host choice; the project still targets `net6.0` and the target app remains Android/ARM64.
The Windows attempt also failed before runner assignment, with runner ID 0, blank runner
name, and an empty step list. A retry of the Ubuntu job and the separate runner-only
smoke test failed with the same absence of step output. No logs or build artifacts were
returned. Consequently, there is no evidence yet that NuGet restore or C# compilation
has actually started.

## Compile-time API reference

The class library uses the upstream `LavaGang.MelonLoader` 0.6.5 NuGet package as a
compile-time reference. This is a conservative API baseline aligned with the public
LemonLoader 0.6.X development line, not a binary-identical copy of LemonLoader 0.6.5.1.
Public MelonLoader/LemonLoader source was previously reviewed for the `MelonMod` entry
point lifecycle, including `OnInitializeMelon`, `OnSceneWasLoaded`, and
`LoggerInstance`. This source/API comparison does not prove binary compatibility with
the Android LemonLoader runtime installed on Quest.

## What this does not prove

- It does **not** prove the upstream MelonLoader 0.6.5 API assembly is binary-compatible
  with the Android LemonLoader 0.6.5.1 runtime.
- It does **not** build or patch an APK.
- It does **not** generate Unity 6.0.54f1 Android ARM64 native dependencies or Munk IL2CPP
  proxy/interoperability assemblies.
- It does **not** prove that the wrist-menu component compiles. The default build excludes
  `src/Unity/**/*.cs`; that menu path is only included with `BuildWristMenu=true` and
  local dummy reference DLLs present.
- The default build, if it runs successfully, is a loader/API smoke-test artifact, **not an
  install-ready Munk mod**. A successful default build cannot establish Quest runtime
  compatibility.

## Why the build is split this way

The game uses IL2CPP, so a menu-enabled build needs references appropriate to the exact
runtime. The supplied decompiler export does not contain a normal Unity managed-assembly
folder or a complete Unity project. The dummy Unity references are compile-time metadata
stubs, not runtime libraries or generated Munk interop assemblies. They must not be copied
to the Quest or shipped as game dependencies.

## Next gate

Restore hosted-runner execution or provide a working .NET 6 build environment. Then
compile the default loader/API smoke test and inspect its output. Before enabling the
Unity-dependent wrist-menu path, obtain correct compile-time references and generated
interop for Munk's exact Unity 6000.0.54f1 Android/ARM64 runtime. Only after that should a
candidate DLL be tested on Quest.
