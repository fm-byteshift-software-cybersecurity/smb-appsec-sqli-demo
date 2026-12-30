# SQL Injection Demonstration Lab

Educational project demonstrating SQL Injection vulnerability detection, remediation, and validation using OWASP ZAP.

This lab is part of the **Cybersecurity Pain Intelligence (CPI)** article series on Application Security for SMBs.

## Disclaimer

This project is **intentionally vulnerable** for educational purposes only. Do not deploy `app_vuln.py` in any environment. It demonstrates a critical security flaw (CWE-89: SQL Injection) that can lead to unauthorized data access.

## Requirements

- Python 3.x
- Flask (`pip install flask` or `sudo apt install python3-flask`)
- OWASP ZAP (preinstalled on Kali Linux or available at [zaproxy.org](https://www.zaproxy.org/))

## Project Structure

```
smb-appsec-sqli-demo/
├── app_vuln.py       # Vulnerable application (string concatenation in SQL query)
├── app_secure.py     # Remediated application (parameterized queries)
└── README.md
```

## Running the Vulnerable Application

```bash
python3 app_vuln.py
```

The application starts at `http://127.0.0.1:5000`.

### Manual Testing

Normal query:
```bash
curl "http://127.0.0.1:5000/search?username=admin"
```

SQL Injection payload (URL-encoded):
```bash
curl "http://127.0.0.1:5000/search?username=%27%20OR%20%271%27%3D%271"
```

Expected result: The application returns all users, demonstrating the vulnerability.

## Automated Detection with OWASP ZAP

1. Start OWASP ZAP:
   ```bash
   zaproxy
   ```

2. In the **Quick Start** tab, enter the target URL:
   ```
   http://127.0.0.1:5000/search?username=test
   ```

3. Click **Attack**.

4. Check the **Alerts** tab for SQL Injection findings (Error-based SQLi).

## Running the Remediated Application

```bash
python3 app_secure.py
```

The application starts at `http://127.0.0.1:5001`.

### Validation

Repeat the OWASP ZAP scan against `http://127.0.0.1:5001/search?username=test`.

Expected result: No SQL Injection alerts. The application uses parameterized queries, preventing injection attacks.

## Technical Details

### Vulnerable Code Pattern (app_vuln.py)
```python
query = f"SELECT * FROM users WHERE username = '{username}'"
results = conn.execute(query).fetchall()
```

User input is directly concatenated into the SQL query string, allowing attackers to manipulate query logic.

### Secure Code Pattern (app_secure.py)
```python
query = "SELECT * FROM users WHERE username = ?"
results = conn.execute(query, (username,)).fetchall()
```

User input is passed as a parameter, separated from the query structure. The database driver treats it as data, not executable code.

## References

- [OWASP SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- [CVE-2023-34362 - MOVEit Transfer SQL Injection](https://nvd.nist.gov/vuln/detail/CVE-2023-34362)
- [CISA Advisory AA23-158A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-158a)

## License

Educational use only. No warranty provided.