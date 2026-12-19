# rawprice-job runbook

What to do when the job fails. Each entry: what you see, why it happens, how to fix it.

## No input path

**Symptom:** `ValueError: RAWPRICE_INPUT_PATH is not set and no path was given`

**Cause:** the job was started with no path on the command line, and the environment variable isn't set in this shell or scheduler.

**Fix:** pass the path (`uv run rawprice-job <path>`) or set `RAWPRICE_INPUT_PATH`. If it runs from a scheduler, check the variable is set there too, not only in your own terminal.

## Input file not found

**Symptom:** `FileNotFoundError: [Errno 2] No such file or directory: '<path>'`

**Cause:** the path points to a file that doesn't exist: a typo, the wrong folder, the file not delivered yet, or an empty path (`""`).

**Fix:** check the path with `ls <path>`. A relative path is read from the folder you run the job in. If the vendor file hasn't arrived, wait for it and re-run; the job only reads, so a re-run is safe.
