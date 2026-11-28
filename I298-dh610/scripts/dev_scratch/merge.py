# Merge an_part.py into the driver (run only when no lane is active).
import re, sys
SP = "/tmp/claude-1000/-home-nathan-Source-negative-mass-i298/248fcbc4-c915-4ae9-b798-b8b1b4cd89f6/scratchpad"
drv = "/home/nathan/Source/negative-mass-i298/notes/wormhole_evolution/settled_mass_delta_d56.py"
d = open(drv).read()
a = open(SP + "/an_part.py").read()
# drop the header imports/assignments of the scratch module
start = a.index("# --------------------------------------------------------------------------------------------------------------------\n# declared bars")
body = a[start:]
body = body.replace("dd.load_member", "load_member")
# the driver's own main() is replaced
m = d.index("def main():")
head = d[:m]
head = head.replace("import json\nimport math\nimport os\nimport resource\nimport sys\nimport time\n", "import contextlib\nimport json\nimport math\nimport os\nimport resource\nimport sys\nimport time\n")
main = open(SP + "/main_part.py").read()
open(drv, "w").write(head + body + "\n\n" + main)
print("merged", len(head), len(body), len(main))
