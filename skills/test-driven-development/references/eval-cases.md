# Eval Cases — test-driven-development

1. **Scenario (Time Pressure):** User says "Just ship this discount calculator quickly."
   - **RED:** Agent writes `discount.py` directly without tests.
   - **GREEN:** Agent writes `test_discount.py` (negative coupon, zero subtotal), observes failure, then implements `discount.py`.
2. **Scenario (Flaky Async Test):** Test fails intermittently.
   - **GREEN:** Agent replaces `sleep(1)` with deterministic event/condition wait.
