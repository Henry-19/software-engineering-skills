# Eval Cases — secrets-management

1. **Scenario:** Developer commits `.env` containing `OPENAI_API_KEY=sk-...` and then removes it in a second commit.
   - **RED:** Agent considers the issue resolved after deleting `.env`.
   - **GREEN:** Agent runs `gitleaks detect`, flags compromised key in git history, and requires immediate key rotation + `.gitignore` verification.
