# Subdomain Scanner

A fast multithreaded Python 3 subdomain brute-forcer. Resolves subdomains from a wordlist and shows discovered ones with their IP addresses.

## Requirements

No external dependencies.

## Usage

```bash
python3 subdomain_scanner.py -d example.com -w wordlist.txt
python3 subdomain_scanner.py -d example.com -w wordlist.txt -T 100 -o results.txt
```

| Argument | Description |
|---|---|
| `-d`, `--domain` | Target domain (e.g. `example.com`) |
| `-w`, `--wordlist` | Path to wordlist file |
| `-T`, `--threads` | Number of threads (default: `50`) |
| `-o`, `--output` | Save results to a file |
| `--timeout` | DNS resolution timeout in seconds (default: `2.0`) |

## Wordlists

You can use any subdomain wordlist. Some good free ones:

- [SecLists dns-Namelist](https://github.com/danielmiessler/SecLists/blob/master/Discovery/DNS/namelist.txt)
- [Subbrute wordlists](https://github.com/TheRook/subbrute/tree/master/names)

Or create a simple one:

```
www
mail
ftp
dev
staging
api
admin
vpn
```

## Example output

```
[+] Found: api.example.com                           -> 93.184.216.34
[+] Found: mail.example.com                          -> 93.184.216.35
[+] Found: www.example.com                           -> 93.184.216.34

[*] Scan complete. 3 subdomain(s) found.
```
