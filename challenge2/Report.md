# Challenge 2 - Semgrep Remediation

## Vulnerabilities Identified

### 1. Command Injection
The application used os.system() with user-controlled input. This could allow an attacker to execute arbitrary operating system commands.

Fix:
- Replaced os.system() with subprocess.run().
- Passed arguments as a list.
- Added hostname validation.

### 2. SQL Injection
The application constructed SQL queries using string interpolation.

Fix:
- Replaced string concatenation with parameterized queries using ? placeholders.

### 3. Insecure Deserialization
The application used pickle.loads() on untrusted input.

Fix:
- Replaced pickle.loads() with json.loads().
- Added JSON validation.

### Additional Finding
Semgrep reported Flask debug mode enabled.

Fix:
- Changed debug=True to debug=False.

## Scan Results

Before remediation:
- Findings: 10

After remediation:
- Findings: 0

## Notes
Semgrep detected command injection and insecure deserialization automatically.
The SQL injection pattern was present but was not flagged by the Semgrep auto ruleset during testing. Manual review confirmed the vulnerability and it was remediated using parameterized SQL queries.