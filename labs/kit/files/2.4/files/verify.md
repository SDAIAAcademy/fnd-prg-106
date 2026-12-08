# Verify a suggested fix

`t3_suggested_water.py` is the water module with the change the assistant suggested in T3. Do not
copy it into `ghreport/`. Try it on a copy:

    uv run python verify_t3.py

The script runs the day's reports and the codebase's own checks with the suggested module in
place of the real one, and prints what it finds. Then answer, each on its `Answer:` line.

1. What did the suggested fix break, and which existing check or report shows it?
Answer:

2. T3's regression check passed. Why was that not evidence that the fix was right?
Answer:

3. The growing manager will act on the water figures. If you had accepted T3's fix, who would be
   accountable for the wrong figure, and what should you show before a fix is accepted?
Answer:

4. Compare your tutor session with T1 and T3: which of your questions kept the thinking with you?
Answer:
