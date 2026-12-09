using UnityEditor;
using UnityEngine;

// Put "AutoIncrementBuildNumber.PreExport" into the build target's
// Advanced settings > Pre-export Method Name in Unity Build Automation.
public static class AutoIncrementBuildNumber
{
#if UNITY_CLOUD_BUILD
    public static void PreExport(UnityEngine.CloudBuild.BuildManifestObject manifest)
    {
        string buildNumber = manifest.GetValue("buildNumber", "0");
        Debug.Log("Setting iOS build number to " + buildNumber);
        PlayerSettings.iOS.buildNumber = buildNumber;
    }
#endif
}
