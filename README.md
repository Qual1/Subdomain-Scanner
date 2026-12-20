# 🌐 Subdomain Scanner

A fast, multithreaded **Python 3** subdomain brute-forcer that resolves candidate subdomains from a wordlist and reports discovered hosts along with their IP addresses.

## ✨ What It Does

* **Multithreaded DNS Resolution:** Queries candidate subdomains concurrently using configurable worker threads (`-T`).
* **Wordlist Brute-Forcing:** Tests entries from any text wordlist file (`-w`) against the target domain (`-d`).
* **IP Mapping & Reporting:** Displays each resolved subdomain with its IP address and optionally saves findings to an output file (`-o`).
* **Timeout Control:** Lets you tune DNS resolution timeouts (`--timeout`) for slow or rate-limited networks.

## 🛠️ Requirements

* **🐍 Python:** Python 3
* **📦 Dependencies:** None — uses the Python standard library only.

## 🚀 Usage

Run a basic scan or tune thread count and export results:

```bash
python3 subdomain_scanner.py -d example.com -w wordlist.txt
python3 subdomain_scanner.py -d example.com -w wordlist.txt -T 100 -o results.txt
```

| Flag | Option | Description |
| :--- | :--- | :--- |
| 🌐 `-d` | `--domain` | Target domain (for example, `example.com`) |
| 📚 `-w` | `--wordlist` | Path to the subdomain wordlist file |
| 🧵 `-T` | `--threads` | Number of worker threads (default: `50`) |
| 💾 `-o` | `--output` | Save discovered subdomains to a file |
| ⏱️ `--timeout` | `--timeout` | DNS resolution timeout in seconds (default: `2.0`) |

## 📚 Wordlists

You can supply any subdomain wordlist. Helpful public lists include:

* 🗂️ [SecLists dns-Namelist](https://github.com/danielmiessler/SecLists/blob/master/Discovery/DNS/namelist.txt)
* 📖 [Subbrute wordlists](https://github.com/TheRook/subbrute/tree/master/names)

Or create a quick custom wordlist (`wordlist.txt`):

```text
www
mail
ftp
dev
staging
api
admin
vpn
```

## 🖥️ Example Output

```text
[+] Found: api.example.com                           -> 93.184.216.34
[+] Found: mail.example.com                          -> 93.184.216.35
[+] Found: www.example.com                           -> 93.184.216.34

[*] Scan complete. 3 subdomain(s) found.
```

## 📝 Notes

* 🔒 **Authorized Recon Only:** Only enumerate subdomains for domains you own or have explicit permission to test.
* ⚡ **DNS Rate Limits:** High thread counts (`-T`) can trigger throttling from upstream resolvers.