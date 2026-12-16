"""exit_table.py: the exit codes of the E jobs of this folder (done/*.rc) against the predictions of the README (EG, EM4, EM6); exit 1 on a mismatch.
A prediction is written in this file before the runs and not changed after them."""
import os
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRED = [  # (job, expected exit, named check or note)
    ('E_c03_1.1281', 0, 'nominal'),
    ('E_c03_1.1281_swapab', 1, 'E0'), ('E_c03_1.1281_c2', 1, 'E0'), ('E_c03_1.1281_noH0p', 1, 'E0'),
    ('E_c03_1.1281_noi', 1, 'E0'), ('E_c03_1.1281_csign', 1, 'E0'),
    ('E_c03_1.1281_drop_H0F', 3, 'refused (retired)'),
    ('E_c03_1.1281_Ecut3', 1, 'SETTLED'), ('E_c03_1.1281_noBW', 1, 'E1'),
    ('E_c03_1.1344', 0, 'nominal'), ('E_c03_1.1344_Ecut3', 0, 'SETTLED passes at 0.10 (silent)'), ('E_c03_1.1344_noBW', 1, 'E1'),
    ('R_130l2n1', 0, 'nominal, E1'), ('R_130l2n1_drop_H0F', 1, 'E1'),
    ('R_130l3n1', 0, 'nominal, E1'), ('R_130l3n1_drop_H0F', 1, 'E1'),
    ('R_110l2n1', 0, 'nominal, E1'), ('R_110l2n1_drop_H0F', 1, 'E1'),
]
bad = 0
print('| job | predicted | exit | check | |')
print('|---|---|---|---|---|')
for job, want, why in PRED:
    p = os.path.join(HERE, 'done', job + '.rc')
    got = int(open(p).read()) if os.path.exists(p) else None
    ok = got == want
    bad += not ok
    print('| %s | %d | %s | %s | %s |' % (job, want, '-' if got is None else got, why, 'ok' if ok else 'MISMATCH'))
sys.exit(1 if bad else 0)
