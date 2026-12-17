#!/usr/bin/env python3

import argparse
import socket
import sys
import os
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime


def get_arguments():
    parser = argparse.ArgumentParser(description="Brute-force subdomains of a target domain")
    parser.add_argument("-d", "--domain", dest="domain", required=True,
                        help="Target domain (e.g. example.com)")
    parser.add_argument("-w", "--wordlist", dest="wordlist",
                        default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "wordlists", "subdomains-5000.txt"),
                        help="Path to wordlist file (default: wordlists/subdomains-5000.txt)")
    parser.add_argument("-T", "--threads", dest="threads", type=int, default=50,
                        help="Number of threads (default: 50)")
    parser.add_argument("-o", "--output", dest="output", default=None,
                        help="Save results to a file")
    parser.add_argument("--timeout", dest="timeout", type=float, default=2.0,
                        help="DNS resolution timeout in seconds (default: 2.0)")
    return parser.parse_args()


def load_wordlist(path):
    if not os.path.exists(path):
        print(f"[-] Wordlist not found: {path}")
        sys.exit(1)
    with open(path, "r", errors="ignore") as f:
        words = [line.strip() for line in f if line.strip()]
    print(f"[+] Loaded {len(words)} words from {path}")
    return words


def resolve_subdomain(domain, word, timeout):
    subdomain = f"{word}.{domain}"
    try:
        socket.setdefaulttimeout(timeout)
        ip = socket.gethostbyname(subdomain)
        return subdomain, ip
    except socket.gaierror:
        return None


def scan(domain, wordlist, threads, timeout):
    found = []
    total = len(wordlist)
    checked = 0

    print(f"\n[+] Scanning {domain} with {threads} threads...\n")

    with ThreadPoolExecutor(max_workers=threads) as executor:
        futures = {
            executor.submit(resolve_subdomain, domain, word, timeout): word
            for word in wordlist
        }
        for future in as_completed(futures):
            checked += 1
            print(f"\r[*] Progress: {checked}/{total}", end="", flush=True)
            result = future.result()
            if result:
                subdomain, ip = result
                print(f"\r[+] Found: {subdomain:<45} -> {ip}")
                found.append((subdomain, ip))

    return found


def save_results(found, output_file, domain):
    with open(output_file, "w") as f:
        f.write(f"Subdomain scan results for: {domain}\n")
        f.write(f"Found {len(found)} subdomain(s)\n\n")
        for subdomain, ip in sorted(found):
            f.write(f"{subdomain} -> {ip}\n")
    print(f"\n[+] Results saved to {output_file}")


if __name__ == "__main__":
    options = get_arguments()

    domain = options.domain.strip().lstrip("http://").lstrip("https://").rstrip("/")
    wordlist = load_wordlist(options.wordlist)

    print(f"\n{'='*55}")
    print(f"  Target  : {domain}")
    print(f"  Words   : {len(wordlist)}")
    print(f"  Threads : {options.threads}")
    print(f"  Started : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*55}")

    found = scan(domain, wordlist, options.threads, options.timeout)

    print(f"\n\n[*] Scan complete. {len(found)} subdomain(s) found.")
    print(f"[*] Finished: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

    if found:
        print(f"{'Subdomain':<45} IP")
        print("-" * 65)
        for subdomain, ip in sorted(found):
            print(f"{subdomain:<45} {ip}")

    if options.output:
        save_results(found, options.output, domain)
