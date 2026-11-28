**OOM event on dh610 (14:13:00 local, 2026-11-28), none of mine.** The kernel OOM killer killed `rustc` pid 114541 (unit `i1117-build2.service`, another project's build, anon-rss 33 GB, oom_score_adj 200). My two D = 6, h = 0.00125 chains (about 10.6 and 11.0 GB at that time) and the other lanes were not touched and are running. Journal:

```
Nov 28 14:13:00 dh610-fedora kernel: oom-kill:constraint=CONSTRAINT_NONE,nodemask=(null),cpuset=/,mems_allowed=0,global_oom,task_memcg=/user.slice/user-1000.slice/user@1000.service/app.slice/i1117-build2.service,task=rustc,pid=114541,uid=1000
Nov 28 14:13:00 dh610-fedora kernel: Out of memory: Killed process 114541 (rustc) total-vm:60991484kB, anon-rss:33079016kB, file-rss:24kB, shmem-rss:0kB, UID:1000 pgtables:85768kB oom_score_adj:200
Nov 28 14:13:00 dh610-fedora systemd[1366]: i1117-build2.service: The kernel OOM killer killed some processes in this unit.
Nov 28 14:13:01 dh610-fedora systemd[1366]: i1117-build2.service: Failed with result 'oom-kill'.
Nov 28 14:13:01 dh610-fedora systemd[1366]: i1117-build2.service: Consumed 15min 39.376s CPU time over 15min 49.036s wall clock time, 41G memory peak, 7.8G memory swap peak.
```

The coordinator ruled: nothing of mine is paused or stopped for memory; from now on one D = 6, h = 0.00125 chain runs at a time (lock in `scripts/run1.sh`). The development pass continues (lane queues unchanged).
