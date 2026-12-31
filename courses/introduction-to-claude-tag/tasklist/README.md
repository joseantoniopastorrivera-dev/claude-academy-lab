# tasklist

A small to-do list for the command line, used as the practice app for the Introduction to Claude Tag course. Issues and pull requests for the Slack exercises target this folder.

## Run it

Run the commands from this folder. Tasks are saved to `tasks.json` in the current folder.

```bash
python tasklist.py add "Write notes"
python tasklist.py add "Submit the report" --due 2026-12-31
python tasklist.py list
python tasklist.py list --pending
python tasklist.py list --overdue
python tasklist.py done 1
python tasklist.py remove 1
```

A pending task becomes overdue the day after its `--due` date, so `list --overdue` leaves out tasks due today.

## Test it

```bash
python -m pytest
```

## Files

| File | Purpose |
| --- | --- |
| `tasklist.py` | Task functions and the command-line interface |
| `test_tasklist.py` | Tests for the task functions |
