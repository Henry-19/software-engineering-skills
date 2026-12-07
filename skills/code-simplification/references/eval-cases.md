# Eval Cases — code-simplification

1. **Scenario:** A 720-line service file has 5-level nested `if/else` blocks and a mysterious `if tz == "UTC+0":` workaround.
   - **RED:** Agent deletes the `tz` check blindly, breaking legacy import parsing.
   - **GREEN:** Agent checks `git log -S`, adds a characterization test for `UTC+0`, flattens nesting with early returns, and splits the file cleanly with all tests green.
