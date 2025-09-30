#!/usr/bin/python3
import zipfile
import time
import sys
import os

# =========================
# Colors
# =========================
RED = '\033[91m'
GREEN = '\033[92m'
YELLOW = '\033[93m'
CYAN = '\033[96m'
RESET = '\033[0m'

# =========================
# Detect Termux
# =========================
def is_termux():
    return os.path.exists("/data/data/com.termux/files/home")

# =========================
# Banner
# =========================
def banner():
    if is_termux():
        platform = "Termux"
    else:
        platform = "Linux"
    print(f"{CYAN}" + "="*60)
    print(f"{CYAN}      CYBER SOJIB | ZeroDay Watch [{platform}]       ")
    print(f"{CYAN}           Python BruteForce Tool               ")
    print(f"{CYAN}         Developer: Cyber Sojib               ")
    print(f"{CYAN}" + "="*60 + f"{RESET}")

# =========================
# Progress
# =========================
def progress(password, attempt):
    # show current attempt (keeps one-line)
    sys.stdout.write(f"\r{YELLOW}Trying [{attempt}]: {password}{RESET}")
    sys.stdout.flush()
    time.sleep(0.003)  # reduce or increase if output too fast/slow

# =========================
# ZIP Attack (reliable check)
# =========================
def zip_attack():
    zip_file = input(f"{CYAN}Enter ZIP file name: {RESET}").strip()
    pass_list = input(f"{CYAN}Enter password list file: {RESET}").strip()

    if not os.path.isfile(zip_file):
        print(f"{RED}ZIP file not found: {zip_file}{RESET}")
        return
    if not os.path.isfile(pass_list):
        print(f"{RED}Password list not found: {pass_list}{RESET}")
        return

    try:
        zip_ref = zipfile.ZipFile(zip_file)
        names = zip_ref.namelist()
        if not names:
            print(f"{RED}ZIP is empty!{RESET}")
            zip_ref.close()
            return
        sample_name = names[0]
    except zipfile.BadZipFile as e:
        print(f"{RED}Bad ZIP file: {e}{RESET}")
        return
    except Exception as e:
        print(f"{RED}ZIP open error: {e}{RESET}")
        return

    attempt = 0
    with open(pass_list, "r", errors="ignore") as f:
        for line in f:
            attempt += 1
            password = line.strip()
            if not password:
                continue
            progress(password, attempt)
            try:
                # try reading a member with the candidate password
                data = zip_ref.read(sample_name, pwd=password.encode('utf-8'))
                # if we get bytes back, success
                if data is not None:
                    print(f"\n{GREEN}[SUCCESS] ZIP Password found: {password}{RESET}\a")
                    zip_ref.close()
                    return
            except RuntimeError:
                # wrong password often raises RuntimeError for zip
                continue
            except zipfile.BadZipFile:
                print(f"\n{RED}Bad ZIP file encountered.{RESET}")
                break
            except Exception:
                # ignore other errors (encoding etc.) and continue
                continue

    print(f"\n{RED}Password not found in list.{RESET}")

# =========================
# PDF Attack (reliable check)
# =========================
def pdf_attack():
    try:
        import PyPDF2
    except ImportError:
        print(f"{RED}PyPDF2 not installed. Install with: pip install PyPDF2{RESET}")
        return

    pdf_file = input(f"{CYAN}Enter PDF file name: {RESET}").strip()
    pass_list = input(f"{CYAN}Enter password list file: {RESET}").strip()

    if not os.path.isfile(pdf_file):
        print(f"{RED}PDF file not found: {pdf_file}{RESET}")
        return
    if not os.path.isfile(pass_list):
        print(f"{RED}Password list not found: {pass_list}{RESET}")
        return

    try:
        reader = PyPDF2.PdfReader(pdf_file)
    except Exception as e:
        print(f"{RED}PDF open error: {e}{RESET}")
        return

    attempt = 0
    with open(pass_list, "r", errors="ignore") as f:
        for line in f:
            attempt += 1
            password = line.strip()
            if not password:
                continue
            progress(password, attempt)
            try:
                res = reader.decrypt(password)
                # try to access a page to confirm
                try:
                    _ = reader.pages[0]
                    print(f"\n{GREEN}[SUCCESS] PDF Password found: {password}{RESET}\a")
                    return
                except Exception:
                    # If decrypt returned positive flag, accept it
                    if res == 1 or res is True:
                        print(f"\n{GREEN}[SUCCESS] PDF Password found (by decrypt return): {password}{RESET}\a")
                        return
                    # else continue
            except Exception:
                # continue trying
                continue

    print(f"\n{RED}Password not found in list.{RESET}")

# =========================
# SAFE Simulation for Online Accounts
# (user sets the 'target' password locally)
# =========================
def safe_simulation_attack(service_name="Service"):
    print(f"{YELLOW}*** NOTICE: This is a LOCAL SIMULATION ONLY for learning. This will NOT attempt real online logins. ***{RESET}")
    # user provides the "correct" password for their own test account (local)
    target_pwd = input(f"{CYAN}Enter the test (correct) password you want to simulate for {service_name}: {RESET}").strip()
    pass_list = input(f"{CYAN}Enter password list file: {RESET}").strip()

    if not os.path.isfile(pass_list):
        print(f"{RED}Password list not found: {pass_list}{RESET}")
        return

    attempt = 0
    with open(pass_list, "r", errors="ignore") as f:
        for line in f:
            attempt += 1
            pwd = line.strip()
            if not pwd:
                continue
            progress(pwd, attempt)
            if pwd == target_pwd:
                print(f"\n{GREEN}[SUCCESS] {service_name} (simulation) password found: {pwd}{RESET}\a")
                return

    print(f"\n{RED}Password not found in list (simulation).{RESET}")

# =========================
# Run All (asks for inputs sequentially)
# =========================
def all_attacks():
    print(f"\n{YELLOW}Starting All Attacks (local/file + simulation)...{RESET}")
    zip_attack()
    pdf_attack()
    safe_simulation_attack("Gmail (simulation)")
    safe_simulation_attack("Facebook (simulation)")
    print(f"{GREEN}All tasks finished!{RESET}")

# =========================
# Main
# =========================
def main():
    banner()
    print(f"\n{YELLOW}1.{RESET} ZIP File Attack (local file)")
    print(f"{YELLOW}2.{RESET} PDF File Attack (local file)")
    print(f"{YELLOW}3.{RESET} Gmail Attack (LOCAL Simulation only)")
    print(f"{YELLOW}4.{RESET} Facebook Attack (LOCAL Simulation only)")
    print(f"{YELLOW}5.{RESET} Run All (local + simulation)")
    print(f"{YELLOW}0.{RESET} Exit")

    choice = input(f"{CYAN}Select Option: {RESET}").strip()

    if choice == "1":
        zip_attack()
    elif choice == "2":
        pdf_attack()
    elif choice == "3":
        safe_simulation_attack("Gmail (simulation)")
    elif choice == "4":
        safe_simulation_attack("Facebook (simulation)")
    elif choice == "5":
        all_attacks()
    elif choice == "0":
        exit()
    else:
        print(f"{RED}Invalid Option!{RESET}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{YELLOW}Interrupted by user. Exiting.{RESET}")