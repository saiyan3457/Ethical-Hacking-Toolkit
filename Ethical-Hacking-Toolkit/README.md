# Ethical Hacking Toolkit

A CLI toolkit that wraps common offensive security utilities (where installed) and generates simple engagement reports.
> This code is for **educational and authorized testing** only. Do not use on networks you do not own or have explicit permission to test.

## Tools Wrapped (optional, if present)
- Metasploit (`msfconsole`)
- Nmap (`nmap`)
- Gobuster (`gobuster`)
- Nikto (`nikto`)
- Burp Suite (manual; placeholder launcher)

## Quick Start
```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt

python toolkit.py --help
```

## Generate a sample report
```bash
python toolkit.py report --target example.com --notes "Baseline recon completed."
```
The markdown/HTML report will be created in `reports/`.
