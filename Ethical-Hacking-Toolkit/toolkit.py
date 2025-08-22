import argparse, subprocess, os, datetime, json
from jinja2 import Template

REPORTS_DIR = os.path.join(os.path.dirname(__file__), "reports")
os.makedirs(REPORTS_DIR, exist_ok=True)

def run_cmd(cmd):
    try:
        return subprocess.check_output(cmd, shell=True, stderr=subprocess.STDOUT, text=True, timeout=120)
    except subprocess.CalledProcessError as e:
        return f"[error] {e.output}"
    except Exception as e:
        return f"[exception] {e}"

def recon_nmap(target):
    cmd = f"nmap -sV -T4 {target}"
    return run_cmd(cmd)

def gobuster_dir(url, wordlist="/usr/share/wordlists/dirb/common.txt"):
    cmd = f"gobuster dir -u {url} -w {wordlist}"
    return run_cmd(cmd)

def nikto_scan(url):
    cmd = f"nikto -h {url}"
    return run_cmd(cmd)

def make_report(target, notes, findings):
    now = datetime.datetime.utcnow().isoformat()
    tpl = Template("""# Penetration Test Report
**Target:** {{ target }}  
**Date (UTC):** {{ now }}

## Notes
{{ notes }}

## Findings (Raw)
```
{{ findings }}
```
""")
    md = tpl.render(target=target, now=now, notes=notes, findings=findings)
    md_path = os.path.join(REPORTS_DIR, f"report_{target.replace('/', '_')}_{int(datetime.datetime.utcnow().timestamp())}.md")
    with open(md_path, "w") as f:
        f.write(md)
    return md_path

def main():
    ap = argparse.ArgumentParser(description="Ethical Hacking Toolkit (educational)")
    sub = ap.add_subparsers(dest="cmd")

    s1 = sub.add_parser("recon", help="Run basic nmap recon")
    s1.add_argument("--target", required=True)

    s2 = sub.add_parser("report", help="Generate simple report")
    s2.add_argument("--target", required=True)
    s2.add_argument("--notes", default="")

    args = ap.parse_args()

    if args.cmd == "recon":
        out = recon_nmap(args.target)
        print(out)
    elif args.cmd == "report":
        findings = "Sample baseline findings.\n- Service enumeration pending."
        path = make_report(args.target, args.notes, findings)
        print("Report created at:", path)
    else:
        ap.print_help()

if __name__ == "__main__":
    main()
