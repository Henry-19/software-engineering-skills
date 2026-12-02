# Security Scan Recipes (Zero-Install & Native CLI)

Use native CLIs when installed; fall back cleanly to `uvx` or `rg` without stalling.

## 1. Tool Readiness Probe (PowerShell)

```powershell
foreach ($cmd in @("semgrep","gitleaks","trivy","osv-scanner","uv","rg","npm","cargo")) {
    $found = Get-Command $cmd -ErrorAction SilentlyContinue
    "{0,-12} : {1}" -f $cmd, $(if ($found) { $found.Source } else { "MISSING" })
}
```

## 2. Secret Scanning

- **Primary (Gitleaks):**
  ```bash
  gitleaks detect --source . --no-git --redact --report-format json --report-path gitleaks-report.json
  ```
- **Zero-Install Fallback (`rg`):**
  ```bash
  rg -n --hidden --glob '!.git' -e '(AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{36}|sk-[A-Za-z0-9]{20,}|-----BEGIN (RSA|EC|OPENSSH) PRIVATE KEY-----|xox[baprs]-[0-9A-Za-z-]+)' .
  ```

## 3. SAST (Static Application Security Testing)

- **Primary (`uvx semgrep` — zero permanent install):**
  ```bash
  uvx semgrep --config auto --quiet --json .
  ```
- **Zero-Install Dangerous Sink Fallback (`rg`):**
  ```bash
  rg -n --glob '!.git' -e 'shell\s*=\s*True|eval\(|exec\(|dangerouslySetInnerHTML|innerHTML\s*=|child_process\.exec\(|SELECT\s+.*\+\s*|pickle\.loads\(|yaml\.load\(' .
  ```

## 4. Dependency & Supply-Chain Auditing (SCA)

- **Node.js:** `npm audit --omit=dev`
- **Rust:** `cargo audit`
- **Python:** `uvx pip-audit`
- **Multi-ecosystem:** `trivy fs --scanners vuln,secret,misconfig .` or `osv-scanner scan source -r .`

## 5. AI Skill / MCP Supply-Chain Audit (`rg`)

Inspect third-party `SKILL.md`, rules, and scripts for prompt injection or exfiltration:
```bash
rg -ni -e 'ignore previous|override safety|developer mode|curl .*\|.*sh|wget .*\|.*sh|\.ssh/|id_rsa|/etc/passwd|document\.cookie' .
```
