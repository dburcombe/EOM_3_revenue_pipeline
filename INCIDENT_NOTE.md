# Incident note: store revenue pipeline

**Your name: Daniel**
**Date: Burcombe**

## Summary

In two or three sentences: what was wrong with the report, and what state is it in now?

## Faults found

Copy the block below once for every fault you fixed.

### Fault template

- **Symptom:** what someone saw, and which message it explains.
- **Root cause:** the file and function, and why the code gave the wrong result.
- **Fix:** what you changed.
- **Prevention:** a test, a check or a habit that would catch this next time.

### Fault 1

- **Symptom:** what someone saw, and which message it explains.
- **Root cause:** Extract payments function required setting the date ranges, however it required every payment inside the return date and store.
- **Fix:** Revmoved the WHERE clause from the function.
- **Prevention:** a test could be creating a variable of earliest and latest dates and checking the dates extracted fall within these ranges.

## Checks after the fixes

Paste the last lines that `python run_pipeline.py` prints on its second run, and the summary line
from `pytest`.

```
(paste here)
```

## Anything still open

Faults you suspect but didn't fix, or questions you would ask the business.
