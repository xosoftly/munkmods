using System;
using UnityEngine;
using UnityEngine.XR;
using MelonLoader;

namespace MunkMods
{
    /// <summary>
    /// IL2CPP-injected wrist menu. Feature switches are UI placeholders only.
    /// </summary>
    [RegisterTypeInIl2Cpp]
    public sealed class WristMenu : MonoBehaviour
    {
        private const float InputCooldown = 0.22f;
        private static readonly string[] FeatureNames = { "Platforms", "Invincibility", "Fly" };
        private readonly bool[] featureStates = new bool[3];

        private InputDevice leftHand;
        private InputDevice rightHand;
        private GameObject menuRoot;
        private Transform panel;
        private TextMesh[] labels;
        private TextMesh[] stateLabels;
        private bool menuOpen;
        private bool previousY;
        private bool previousA;
        private float nextInputTime;
        private float nextNavigationTime;
        private int selectedIndex;

        // Required constructor for an IL2CPP-injected MonoBehaviour.
        public WristMenu(IntPtr ptr) : base(ptr) { }

        public void Start()
        {
            RefreshDevices();
            BuildMenu();
            SetMenuVisible(false);
        }

        public void Update()
        {
            if (!leftHand.isValid || !rightHand.isValid)
                RefreshDevices();

            ReadMenuButton();
            if (!menuOpen)
                return;

            FollowLeftWrist();
            ReadMenuNavigation();
        }

        private void RefreshDevices()
        {
            leftHand = InputDevices.GetDeviceAtXRNode(XRNode.LeftHand);
            rightHand = InputDevices.GetDeviceAtXRNode(XRNode.RightHand);
        }

        private void ReadMenuButton()
        {
            bool yPressed = false;
            if (leftHand.isValid)
                leftHand.TryGetFeatureValue(CommonUsages.secondaryButton, out yPressed);

            if (yPressed && !previousY && Time.unscaledTime >= nextInputTime)
            {
                SetMenuVisible(!menuOpen);
                nextInputTime = Time.unscaledTime + InputCooldown;
            }
            previousY = yPressed;
        }

        private void ReadMenuNavigation()
        {
            Vector2 stick = Vector2.zero;
            if (rightHand.isValid)
                rightHand.TryGetFeatureValue(CommonUsages.primary2DAxis, out stick);

            if (Time.unscaledTime >= nextNavigationTime)
            {
                if (stick.y > 0.65f)
                {
                    selectedIndex = (selectedIndex + FeatureNames.Length - 1) % FeatureNames.Length;
                    nextNavigationTime = Time.unscaledTime + 0.28f;
                    RefreshMenuText();
                }
                else if (stick.y < -0.65f)
                {
                    selectedIndex = (selectedIndex + 1) % FeatureNames.Length;
                    nextNavigationTime = Time.unscaledTime + 0.28f;
                    RefreshMenuText();
                }
            }

            bool aPressed = false;
            if (rightHand.isValid)
                rightHand.TryGetFeatureValue(CommonUsages.primaryButton, out aPressed);

            if (aPressed && !previousA && Time.unscaledTime >= nextInputTime)
            {
                featureStates[selectedIndex] = !featureStates[selectedIndex];
                nextInputTime = Time.unscaledTime + InputCooldown;
                RefreshMenuText();
            }
            previousA = aPressed;
        }

        private void BuildMenu()
        {
            menuRoot = new GameObject("MunkMods_WristMenu");
            panel = menuRoot.transform;

            GameObject body = GameObject.CreatePrimitive(PrimitiveType.Cube);
            body.name = "Panel";
            body.transform.SetParent(panel, false);
            body.transform.localScale = new Vector3(0.30f, 0.235f, 0.012f);
            SetColor(body, new Color(0.075f, 0.045f, 0.12f));

            CreateText("MUNK MODS", new Vector3(-0.125f, 0.083f, -0.009f),
                0.010f, new Color(0.75f, 0.43f, 1f), TextAnchor.MiddleLeft);
            CreateText("CLIENT-SIDE MENU / 0.1", new Vector3(-0.125f, 0.060f, -0.009f),
                0.0048f, new Color(0.62f, 0.56f, 0.70f), TextAnchor.MiddleLeft);

            labels = new TextMesh[FeatureNames.Length];
            stateLabels = new TextMesh[FeatureNames.Length];

            for (int i = 0; i < FeatureNames.Length; i++)
            {
                float y = 0.020f - i * 0.052f;
                GameObject row = GameObject.CreatePrimitive(PrimitiveType.Cube);
                row.name = "Row_" + FeatureNames[i];
                row.transform.SetParent(panel, false);
                row.transform.localPosition = new Vector3(0f, y, -0.009f);
                row.transform.localScale = new Vector3(0.265f, 0.041f, 0.004f);
                SetColor(row, new Color(0.15f, 0.105f, 0.21f));

                labels[i] = CreateText(FeatureNames[i], new Vector3(-0.119f, y, -0.012f),
                    0.0065f, Color.white, TextAnchor.MiddleLeft);
                stateLabels[i] = CreateText("OFF", new Vector3(0.083f, y, -0.012f),
                    0.0055f, new Color(0.65f, 0.60f, 0.70f), TextAnchor.MiddleCenter);
            }

            CreateText("RIGHT STICK: SELECT  /  A: TOGGLE",
                new Vector3(-0.125f, -0.102f, -0.009f), 0.0038f,
                new Color(0.62f, 0.56f, 0.70f), TextAnchor.MiddleLeft);
            RefreshMenuText();
        }

        private TextMesh CreateText(string value, Vector3 localPosition, float characterSize,
            Color color, TextAnchor anchor)
        {
            GameObject textObject = new GameObject("Text_" + value.Replace(' ', '_'));
            textObject.transform.SetParent(panel, false);
            textObject.transform.localPosition = localPosition;

            TextMesh text = textObject.AddComponent<TextMesh>();
            text.text = value;
            text.characterSize = characterSize;
            text.fontSize = 64;
            text.anchor = anchor;
            text.alignment = TextAlignment.Left;
            text.color = color;
            text.richText = false;
            return text;
        }

        private void RefreshMenuText()
        {
            if (labels == null || stateLabels == null)
                return;

            for (int i = 0; i < FeatureNames.Length; i++)
            {
                labels[i].color = i == selectedIndex
                    ? new Color(0.82f, 0.62f, 1f) : Color.white;
                stateLabels[i].text = featureStates[i] ? "ON" : "OFF";
                stateLabels[i].color = featureStates[i]
                    ? new Color(0.68f, 1f, 0.72f)
                    : new Color(0.65f, 0.60f, 0.70f);
            }
        }

        private void FollowLeftWrist()
        {
            if (!leftHand.isValid)
                return;

            if (leftHand.TryGetFeatureValue(CommonUsages.devicePosition, out Vector3 position) &&
                leftHand.TryGetFeatureValue(CommonUsages.deviceRotation, out Quaternion rotation))
            {
                Quaternion wristRotation = rotation * Quaternion.Euler(25f, 0f, 0f);
                panel.SetPositionAndRotation(
                    position + rotation * new Vector3(0.045f, 0.075f, 0.105f),
                    wristRotation);
            }
        }

        private void SetMenuVisible(bool visible)
        {
            menuOpen = visible;
            if (menuRoot != null)
                menuRoot.SetActive(visible);
        }

        private static void SetColor(GameObject target, Color color)
        {
            Collider collider = target.GetComponent<Collider>();
            if (collider != null)
                collider.enabled = false;

            Renderer renderer = target.GetComponent<Renderer>();
            if (renderer != null)
                renderer.material.color = color;
        }

        public void OnDestroy()
        {
            if (menuRoot != null)
                Destroy(menuRoot);
        }
    }
}
