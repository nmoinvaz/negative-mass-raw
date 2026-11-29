# I181-mac-review: the coordinator's reruns of #181 and #182

Issues: https://github.com/nmoinvaz/negative-mass/issues/181 and /182. Runs read: `I181-rpi5` (1a4b0ae8), `I182-rpi5` (f4f0ac9d).

- Both scripts need Singular, which is on rpi5 only, so the reruns ran there (by `hc exec`, in throwaway worktrees under /tmp, nice 15):
  `rerun_181_rpi5.txt` (`sum_products_cc.py --no-controls`, 9605546): 11 of 11; `rerun_182_rpi5.txt` (`sum_products_c.py --no-controls`,
  1b7956c): 7 of 7. Every check line equals the output of record. Same machine and Singular as the record, so this is a reproduction,
  not a cross-machine check. #182's hand steps await #460.
