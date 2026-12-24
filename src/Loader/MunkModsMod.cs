using MelonLoader;

#if MUNK_GAME_REFS
using UnityEngine;
#endif

[assembly: MelonInfo(typeof(MunkMods.Loader.MunkModsMod), "MunkMods", "0.1.0", "xosoftly")]

namespace MunkMods.Loader;

/// <summary>
/// Loader entry point. The scene callback is used because IL2CPP-injected Unity
/// components must not be added before Unity has loaded a scene.
/// </summary>
public sealed class MunkModsMod : MelonMod
{
#if MUNK_GAME_REFS
    private GameObject? _menuHost;
#endif

    public override void OnInitializeMelon()
    {
        LoggerInstance.Msg("MunkMods loaded.");
#if MUNK_GAME_REFS
        LoggerInstance.Msg("Wrist menu component will be created after the first scene loads.");
#else
        LoggerInstance.Warning("Built without Munk Unity reference assemblies; menu component is not included.");
#endif
    }

#if MUNK_GAME_REFS
    public override void OnSceneWasLoaded(int buildIndex, string sceneName)
    {
        if (_menuHost != null)
            return;

        _menuHost = new GameObject("MunkMods_Runtime");
        UnityEngine.Object.DontDestroyOnLoad(_menuHost);
        _menuHost.AddComponent<MunkMods.WristMenu>();
        LoggerInstance.Msg($"Wrist menu host created after scene {buildIndex}: {sceneName}");
    }

    public override void OnDeinitializeMelon()
    {
        if (_menuHost != null)
            UnityEngine.Object.Destroy(_menuHost);

        _menuHost = null;
    }
#endif
}
