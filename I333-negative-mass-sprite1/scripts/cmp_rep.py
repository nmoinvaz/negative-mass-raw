#!/usr/bin/env python3
"""cmp_rep.py DIR_A DIR_B: bit-for-bit comparison of two runs of the same point (pstar points ignoring wall time, p*, series, locus, member rows ignoring wall time)."""
import json, os, sys, numpy as np
A, B = sys.argv[1], sys.argv[2]
def strip(d): return {k: v for k, v in d.items() if k != "secs"}
a = [strip(json.loads(l)) for l in open(A + "/pstar/points.jsonl")]
b = [strip(json.loads(l)) for l in open(B + "/pstar/points.jsonl")]
print("pstar points identical (ignoring secs):", a == b, len(a), len(b))
sa, sb = json.load(open(A + "/pstar/summary.json")), json.load(open(B + "/pstar/summary.json"))
print("p* equal:", sa["ps"] == sb["ps"], repr(sa["ps"]), repr(sb["ps"]), "difference", sb["ps"] - sa["ps"])
za, zb = np.load(A + "/chain/series.npz"), np.load(B + "/chain/series.npz")
print("series equal:", all(np.array_equal(za[k], zb[k]) for k in za.files))
la, lb = np.load(A + "/member/locus.npz"), np.load(B + "/member/locus.npz")
print("locus equal:", all(np.array_equal(la[k], lb[k]) for k in la.files))
ma, mb = json.load(open(A + "/member/member.json")), json.load(open(B + "/member/member.json"))
print("member.json equal (ignoring secs):", strip(ma) == strip(mb))
