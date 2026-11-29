## 8. Slips

- `direct_indep` first used `dict(a, **{4: ...})` with an integer key (`TypeError`); fixed in development.
- The "live" bar of `direct_indep` could not tell random tails from true tails (control `dir-tails-true` silent); the bar
  was changed in development (section 0 item 3). The threshold 5 was chosen after the factor 22 was seen.
- `own-slope` as first written made the symbolic jets blow up (no result in 19 minutes); stopped by pid and redefined.
- The script's commit title is 74 characters (rule: 72); noticed after the push, and pushed commits are not amended.
- A Monitor call at the start failed because the tool schema was not loaded; no effect on any run.
