# Reflection

**1. Which issues were easiest and hardest to fix?**
Style issues (Flake8 blank lines, Pylint docstrings and naming) were easiest because they are mechanical. The hardest was the Bandit `os.system` finding, because the fix needed a different approach (`glob` + `os.remove`) and not just a formatting change. The logic bugs (off-by-one capacity, unknown classes, negative seats) needed me to run the program and read its output, since no tool flagged them.

**2. Did the tools report any false positives, or miss anything?**
I did not find real false positives. Some Pylint messages, such as missing docstrings, are low value for a small script but are still harmless to fix. The tools missed the most important functional bugs: `>` instead of `>=` in the capacity check, a non-existent class being bookable, and negative capacity being accepted. Static analysis cannot know the intended behaviour, so it complements testing and does not replace it.

**3. How would you integrate these tools into a real workflow?**
Run Flake8 and Pylint as pre-commit hooks and in CI on every pull request, and fail the build on Bandit High/Medium findings or a Pylint score below a threshold (for example 9.5). This catches problems before code review so reviewers can focus on design and logic.

**4. How did static analysis improve the code?**
Security: the shell injection risk is gone. Reliability: no shared mutable default, no leaked file handle, no swallowed exceptions. Maintainability: consistent PEP 8 style, snake_case names, docstrings, and a main guard so the module can be imported and tested. The Pylint score went from 6.60 to 10.00 and Bandit and Flake8 are clean.
