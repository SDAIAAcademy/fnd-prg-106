# Bug report: readings went missing, from the growing manager

> The report for GH-A on 2026-10-14 says 24 readings. The logger writes one every 15 minutes, so a
> full day is 96, and the report of version 1.1 said 96 for the very same file. The notes list is
> also much longer than it used to be. Nobody remembers changing anything about readings.

`repo/` is the project's history: twenty commits by the data analyst, with the versions tagged
v1.0, v1.1, v1.2 and v1.3. Find the first commit that is bad, without reading every diff.

Two ways, both allowed (the second needs no Git knowledge beyond checkout):

1. **git bisect.** Write `probe.py`, then let Git halve the history for you:

       cd repo
       git bisect start HEAD v1.1          # bad first, then good
       git bisect run uv run --no-project python ../probe.py
       git bisect log                      # copy this into your DEBUG_LOG.md entry
       git bisect reset                    # back to main when you are done

2. **By hand over tagged versions.** `git checkout v1.2`, run the report, decide good or bad,
   then halve the commits between the last good and the first bad tag with `git log --oneline`
   and `git checkout <id>`. Finish with `git checkout main`.

Hand in: the id of the first bad commit in `answer.txt`, one complete entry in `DEBUG_LOG.md`
(the shrunk case can be "the GH-A file"; the regression check is the probe or a check you add).
