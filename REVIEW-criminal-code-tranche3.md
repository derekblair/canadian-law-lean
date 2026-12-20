# Crossed review — PR #9: M3 tranche 3 (Criminal Code Parts V, VI and VII)

**Status: IN PROGRESS.** This file is the review's checkpoint; it is replaced by the
verdict when the gate run and the checks end.

Reviewed PR head: `b4adcd7f680f5abafc8ffbfaed16b705296a649a` (draft PR #9, branch
`criminal-code-tranche3`, not moved at the review's start on 2026-12-19). Reviewer: the
crossed-review lane `criminal-code-review3` on nibbles, in its own worktree; the tranche was
authored in the `criminal-code-tranche3` worktree. The reviewer authored none of the tranche.
Not merged; not marked ready for review.

## What this checkpoint records

- The worktree was clean at `b4adcd7f` and `origin/criminal-code-tranche3` was `b4adcd7f`
  after a fresh fetch.
- The lane is capped at 4 GiB (`memory.max`), throttled at 3 GiB (`memory.high`) and may use
  the host's swap (`memory.swap.max` unlimited; about 7 GiB free on the host at the start).
  The gate's own `lake build` would run one job per core, so it is run here through a
  driver of the lane (`.work/`, not in the branch) that changes no check: Lake is started by
  absolute path with `LEAN_NUM_THREADS=1` — the thread count of `lean` and the job count of
  Lake 5.0.0, which has no jobs option — under a watchdog that kills the build's process
  group if the lane's anonymous memory passes 3,500 MB, if its swap use grows by more than
  2,000 MB, if it runs past its wall-clock limit, or if it uses under 2 % of a core for ten
  minutes. `tools/verify.py` itself is unmodified.
- A first attempt at standing the driver up lost 2 h 25 m to a defect of the driver alone
  (its `lake` shim resolved `lake` through `PATH` and re-entered itself); the coordinator
  stopped the spinning process. Nothing of the repository, the build or the evidence was
  touched by it.
