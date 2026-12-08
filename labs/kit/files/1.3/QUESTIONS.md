# From the command to the line

The data analyst runs `python -m ghreport data/2026-10-14`. Read the code; do not run a debugger
and do not ask an assistant. You may run the report itself and `grep` (or your editor's search).
Write each answer on its `Answer:` line, then explain two of them aloud to your partner.

1. Which file runs first when the analyst types `python -m ghreport ...`, and which function in it
   does the work?
Answer:

2. Name the functions that turn one CSV file into rows with numbers in them. In which file are they?
Answer:

3. Where are the plausibility limits written, and what happens to a humidity reading of 104.0?
Answer:

4. When a logger writes the same reading twice, which line decides that the second copy is dropped,
   and how does the analyst find out it happened?
Answer:

5. The report says `dry hours          1.50 h` for GH-A. Which line computes it, and why does it
   divide by 4? (The path to the water figure goes into `callpath.txt`.)
Answer:

6. Without running anything new: if one file had no rows at all after the header, which line would
   fail first, and with which kind of error?
Answer:
