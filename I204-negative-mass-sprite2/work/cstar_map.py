# the map of #205 (conical_cstar.py: eta_pred, amp_A, c_pred, slope_c), imported read-only
import importlib.util, os, sys
_P = os.path.expanduser("~/w204/notes/warp/conical_cstar.py")
def load():
    old = sys.argv
    sys.argv = ["conical_cstar.py", "predict"]
    spec = importlib.util.spec_from_file_location("conical_cstar_ro", _P)
    m = importlib.util.module_from_spec(spec)
    sys.modules["conical_cstar_ro"] = m
    spec.loader.exec_module(m)
    sys.argv = old
    return m
