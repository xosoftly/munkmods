using MelonLoader;

[assembly: MelonInfo(typeof(MunkMods.Loader.MunkModsMod), "MunkMods", "0.1.0", "xosoftly")]

namespace MunkMods.Loader;

/// <summary>
/// Loader entry-point smoke test. It deliberately does not touch game state,
/// networking, health, movement, or anti-cheat systems.
/// </summary>
public sealed class MunkModsMod : MelonMod
{
    public override void OnInitializeMelon()
    {
        LoggerInstance.Msg("MunkMods entry point initialized.");
        LoggerInstance.Msg("This build is a loader/API smoke test; the wrist menu is not attached yet.");
    }
}
