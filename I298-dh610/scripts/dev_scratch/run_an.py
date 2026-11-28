import sys, os
sys.path.insert(0, "/home/nathan/Source/negative-mass-i298/notes/wormhole_evolution")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import an_part
ns = tuple(int(x) for x in sys.argv[1].split(","))
an_part.NS = ns
if len(sys.argv) > 4:
    an_part.MUT = sys.argv[4]
    an_part.MUTATIONS = {}
raw = os.path.expanduser("~/Source/negative-mass-raw/I298-dh610")
sys.exit(an_part.analyze_cmd(sys.argv[2], sys.argv[3]))
