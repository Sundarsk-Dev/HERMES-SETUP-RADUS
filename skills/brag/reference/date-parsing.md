# Date ranges

Use the user's timezone or the session timezone. Reuse an explicit interval.
"Today" and "yesterday" are local calendar dates; "week" starts Monday;
"last week" is the preceding Monday through Sunday. Rolling N-day requests
cover the stated N calendar dates including today unless the user specifies elapsed time.
Record the chosen start/end dates and timezone; use inclusive dates in the report
and adapt query boundaries to each provider's timestamp semantics.

Use the available clock or language date tools, with Windows-compatible commands.
Do not inject shell substitutions or query Git identity just to compute dates.
When a supplied record lacks a date, mark it unknown rather than silently including
it in a precise interval.
