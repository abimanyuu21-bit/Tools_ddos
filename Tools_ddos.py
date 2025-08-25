import os
import time

# Warna biar keren
RED = "\033[91m"
GREEN = "\033[92m"
CYAN = "\033[96m"
RESET = "\033[0m"

def banner():
    os.system("clear")
    print(RED + r"""
   ██████╗ ██████╗  ██████╗ ███████╗
  ██╔═══██╗██╔══██╗██╔════╝ ██╔════╝
  ██║   ██║██████╔╝██║  ███╗█████╗  
  ██║   ██║██╔═══╝ ██║   ██║██╔══╝  
  ╚██████╔╝██║     ╚██████╔╝███████╗
   ╚═════╝ ╚═╝      ╚═════╝ ╚══════╝
    """ + RESET)
    print(CYAN + "       Tools Uji Coba Edukasi\n" + RESET)
    print(GREEN + "        DEV : @ABI_STOREEE\n" + RESET)
    print("="*50)

def main():
    banner()
    target = input(RED + "[?] Masukkan URL target: " + RESET)
    port = input(RED + "[?] Masukkan port (default 80): " + RESET) or "80"
    threads = input(RED + "[?] Jumlah thread (default 10): " + RESET) or "10"

    print(CYAN + f"\nTarget: {target}:{port}" + RESET)
    print(CYAN + f"Threads: {threads}" + RESET)
    print(GREEN + "\n[!] Uji coba dimulai...\n" + RESET)

    # Dummy loop simulasi "attack"
    for i in range(1, 6):
        print(f"{RED}>> Mengirim request ke {target}... ({i}){RESET}")
        time.sleep(1)
    print(GREEN + "\n[✓] Uji coba selesai!" + RESET)

if __name__ == "__main__":
    main()
