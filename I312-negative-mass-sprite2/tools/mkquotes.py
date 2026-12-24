import sys, textwrap
sys.argv = ["x"]
sys.path.insert(0, "/home/sprite/w312/notes/black_universe")
import first_law_lit as m
LOC = {
 "iw_abs": "abstract", "iw_delL": "(20)", "iw_Legrav": "(61)", "iw_thgr": "(62)", "iw_omega": "(44)", "iw_J": "(49)", "iw_Q": "(51)", "iw_Qegrav": "(64)",
 "iw_deltaj": "(75)", "iw_fundid": "(77)", "iw_fundcond": "text after (77)", "iw_E": "(83)", "iw_Komar": "text after (86)", "iw_ADM": "(89), last line of the display",
 "iw_longrange": "text after (89)", "iw_k": "(91)", "iw_tunit": "text after (91)", "iw_fl": "(92)", "iw_S": "(93)", "iw_1law": "(94)", "iw_kappa": "text after (94)",
 "iw_thm": "Theorem 6.1", "iw_dS": "(95)", "iw_X": "(117)", "iw_area": "(118)", "iw_matter": "text after (118)", "iw_examples": "Sec. 5", "iw_lovelock": "Sec. 5",
 "w_kappa": "(1)", "w_j": "(7)", "w_Q": "(9)", "w_delj": "(14)", "w_dE": "(16)", "w_ADM": "text after (20)", "w_fl": "(23)", "w_Qt": "(24)", "w_fl2": "(25)", "w_S": "(26)",
 "w_unit": "abstract", "w_bch": "first paragraph", "w_jprime": "(28)", "w_action": "(29)",
 "lr_bh1": "(5)", "lr_stat": "text after (5)", "lr_first": "(7)", "lr_long": "text after (7)", "lr_zeroth": "Sec. 2", "lr_intro": "Sec. 2",
 "behiel_abs": "abstract (INSPIRE record 3136394)", "bo_abs": "abstract", "bo_smarr": "(4.20)", "bo_smarr2": "(4.22)", "bo_iV": "(4.23)", "bo_Phi": "(4.24)",
 "bo_dim": "text after (4.20)", "bo_dual": "Sec. 5",
 "gkk_1": "(1)", "gkk_T": "text before (1)", "gkk_3": "(3)", "gkk_BCH": "text after (4)", "gkk_9": "(9)", "gkk_10": "(10)",
 "ding_abs": "abstract", "ding_f": "(C2)", "ding_T": "(C4)", "ding_inf": "(C7)", "ding_hor": "(C8)", "ding_smarr": "(C9)", "ding_strange": "after (C9)",
 "mn_abs": "abstract",
}
def block(prefix):
    out = []
    for qid, key, text in m.QUOTES:
        if qid.startswith(prefix):
            lines = textwrap.wrap(m._norm(text), 112, break_long_words=False, break_on_hyphens=False)
            out.append(f"[{LOC.get(qid, '?')}]")
            out.extend("  " + l for l in lines)
    return "\n".join(out)
if __name__ == "__main__":
    for p in sys.argv[1:]:
        print(block(p))
