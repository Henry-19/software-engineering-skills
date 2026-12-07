# Eval Cases — accessibility-engineering

1. **Scenario:** Modal dialog built with `<div class="modal">` and `<span onClick={close}>X</span>`.
   - **RED:** Keyboard users cannot reach the close button or press `Escape`.
   - **GREEN:** Replaced with native `<dialog>` / `role="dialog"`, `<button aria-label="Close">`, `Escape` handler, and focus restoration.
