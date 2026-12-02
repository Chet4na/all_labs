# Issue Table: gym_system.py

Line numbers refer to the **original** file. Ordered by severity.

| Issue | Type | Line(s) | Description | Fix Approach |
|-------|------|---------|-------------|--------------|
| Shell command injection (Bandit B605, High) | Security | 36 | `os.system("rm -f " + prefix + "*.json")` builds a shell command from a string, so a crafted `prefix` can run arbitrary commands. | Replaced with `glob.glob(prefix + "*.json")` and `os.remove()`. No shell involved. |
| Off-by-one capacity check | Bug | 11 | `len(roster) > capacity` lets one extra person in (Yoga capacity 3 accepted 4 members). | Changed to `>=`. |
| Unknown class accepted | Bug | 9-11 | "Pilates" is not in `class_capacity`; `.get(..., 0)` gives 0, but the check passed for the first booking, so M5 was booked into a class that does not exist. | Reject any class not in `class_capacity` ("Unknown class"). |
| Negative capacity accepted | Bug | 24-25 | `set_capacity("Spin", -2)` stored -2, so every Spin booking failed silently. | Validate `seats >= 0`, otherwise print an error and return False. |
| Mutable default argument (Pylint W0102) | Bug | 8 | `attendance_log=[]` is created once and shared across all calls. | Default to `None`, create a new list inside the function. |
| Bare except (Pylint W0702, Flake8 E722) | Bug / Style | 21 | Catches everything, including `KeyboardInterrupt`, and hides real errors. | Catch `(KeyError, ValueError)` only. |
| File never closed (Pylint R1732, W1514) | Bug | 32 | `open()` without `with` or `encoding`; data may not be flushed. | Use `with open(file, "w", encoding="utf-8")`. |
| Unvalidated `int(n)` | Bug | 53 | Non-numeric input crashes the program with `ValueError`. | Wrap in try/except, fall back to 1 guest. |
| Missing blank lines (Flake8 E302, E305) | Style | 8, 18, 24, 27, 31, 35, 38, 42, 58 | PEP 8 needs 2 blank lines around top-level definitions. | Added blank lines. |
| Code runs on import | Design | 58 | `main()` is called at module level. | Added `if __name__ == "__main__":` guard. |
| Non-snake_case name (Pylint C0103) | Style | 27 | `addMembers` violates naming convention. | Renamed to `add_members` (call sites updated). |
| `%` string formatting (Pylint C0209) | Style | 15 | Old-style formatting. | Replaced with an f-string. |
| Iterating dict keys then indexing (Pylint C0206) | Style | 39-40 | `for c in rosters: rosters[c]` | Use `.items()`. |
| Missing docstrings (Pylint C0114, C0116) | Documentation | 1, 8, 18, 24, 27, 31, 35, 38, 42 | Module and all functions undocumented. | Added docstrings. |

## Results

| Tool | Before | After |
|------|--------|-------|
| Pylint | 6.60/10 | 10.00/10 |
| Bandit | 1 High | 0 issues |
| Flake8 | 10 violations | 0 violations |
