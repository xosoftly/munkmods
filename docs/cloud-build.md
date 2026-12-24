# Cloud build pipeline

## What this does

The repository now has a GitHub Actions workflow at `.github/workflows/build-mod.yml`.
It is intended to compile `src/MunkMods.csproj` on a hosted Ubuntu runner using the .NET 6 SDK and upload
`MunkMods.dll` as the `munkmods-api-smoke-test` artifact. The first three observed build runs failed at job startup, before any step output was exposed; the GitHub integration returned no downloadable logs or artifacts. A separate runner-only smoke workflow also failed with no steps/logs, so this route has not been validated.

The class library uses the official upstream `LavaGang.MelonLoader` 0.6.5 NuGet package as a
compile-time reference. This is a conservative API baseline aligned with the public
LemonLoader 0.6.X development line, not a binary-identical copy of LemonLoader 0.6.5.1. The official MelonLoader documentation specifies a .NET 6 class library for IL2CPP
mods. LemonLoader's public `0.7.0` source uses the same `MelonMod` / `MelonBase`
entry-point lifecycle, including `OnInitializeMelon`, `OnUpdate`, and `LoggerInstance`.
The 0.6.X `MelonMod` source also retains the same public class structure.

## What this does not prove

- It does **not** prove the upstream MelonLoader 0.6.5 API assembly is binary-compatible
  with the Android LemonLoader 0.6.5.1 runtime installed on Quest.
- It does **not** build or patch an APK.
- It does **not** generate Unity 6.0.54f1 Android ARM64 native dependencies or Munk IL2CPP
  proxy/interoperability assemblies.
- It does **not** include the old Unity component in the build. That file is excluded until
  the correct Unity/XR reference assemblies are identified.
- The default build (when CI is operational) is a loader/API smoke-test artifact, **not an install-ready Munk mod**. To compile the wrist-menu code path, first extract the Unity dummy references into `lib/`, then build with `-p:BuildWristMenu=true`. That compile still does not prove runtime compatibility.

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
Quest mod DLL. The next CI check must compile the current class library against the pinned
0.6.5 package before any installation experiment is considered.
