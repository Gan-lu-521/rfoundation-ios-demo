import re
import sys
from pathlib import Path

path = Path("ProjectSettings/EditorBuildSettings.asset")
text = path.read_text(encoding="utf-8")

# Only the basic AR demo scenes. Advanced scenes need a paid Apple account
# and make the cloud build much slower.
keep = (
    "Assets/Scenes/Menu/MenuLoader.unity",
    "Assets/Scenes/Menu/Menu.unity",
    "Assets/Scenes/SimpleAR/SimpleAR.unity",
    "Assets/Scenes/CheckSupport/Check Support.unity",
)

pattern = re.compile(r"  - enabled: [01]\n    path: (.*?)\n    guid: (.*?)\n")

kept = []
def replace(match):
    scene = match.group(1)
    if scene in keep:
        kept.append(scene)
        return match.group(0)
    return ""

new_text = pattern.sub(replace, text)
if len(kept) < 3:
    print("ERROR: expected to keep at least 3 scenes, kept: %r" % kept, file=sys.stderr)
    sys.exit(1)

path.write_text(new_text, encoding="utf-8")
print("Kept %d scenes for the iOS demo:" % len(kept))
for scene in kept:
    print("  " + scene)
