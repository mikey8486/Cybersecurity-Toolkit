#!/usr/bin/env python3
import tkinter as tk
from tkinter import scrolledtext, messagebox
import subprocess, threading, shutil, os

APP = "CyberSecurity Toolkit – Pro Edition"

# ---------- CORE ----------
def has(tool):
    return shutil.which(tool) is not None

def run(cmd, tool=None, pkg=None):
    output.clear()
    if tool and not has(tool):
        ask_install(tool, pkg or tool, cmd)
        return
    threading.Thread(target=exec_cmd, args=(cmd,), daemon=True).start()

def exec_cmd(cmd):
    try:
        p = subprocess.Popen(
            cmd, shell=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True
        )
        for line in p.stdout:
            output.write(line)
    except Exception as e:
        output.write(str(e))

def ask_install(tool, pkg, cmd):
    if not messagebox.askyesno(
        "Tool Missing",
        f"'{tool}' is not installed.\n\nInstall it now?"
    ):
        output.write(f"[!] {tool} not installed. Cancelled.\n")
        return

    def install():
        output.write(f"[+] Installing {pkg}...\n")
        p = subprocess.Popen(
            f"pkexec apt update && pkexec apt install -y {pkg}",
            shell=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True
        )
        for line in p.stdout:
            output.write(line)

        if has(tool):
            output.write(f"[✓] {tool} installed successfully\n\n")
            exec_cmd(cmd)
        else:
            output.write(f"[✗] Failed to install {tool}\n")

    threading.Thread(target=install, daemon=True).start()

# ---------- TOOL COMMANDS ----------
def nmap():      run(f"nmap -T4 -F {t.get()}", "nmap")
def rustscan():  run(f"rustscan -a {t.get()}", "rustscan")
def masscan():   run(f"masscan {t.get()} -p1-1000", "masscan")
def whois():     run(f"whois {t.get()}", "whois")
def dnsenum():   run(f"dnsenum {t.get()}", "dnsenum")
def nikto():     run(f"nikto -h {t.get()}", "nikto")
def gobuster():  run(
    f"gobuster dir -u {t.get()} -w /usr/share/wordlists/dirb/common.txt",
    "gobuster"
)
def headers():   run(f"curl -I {t.get()}", "curl")
def ping():      run(f"ping -c 3 {t.get()}")
def trace():     run(f"traceroute {t.get()}", "traceroute")
def md5():       run(f"echo -n '{t.get()}' | md5sum")
def sha():       run(f"echo -n '{t.get()}' | sha256sum")
def tcpdump():   run("tcpdump -i any -c 10", "tcpdump")

# ---------- UI ----------
class Output:
    def __init__(self, w): self.w = w
    def clear(self): self.w.delete("1.0", tk.END)
    def write(self, x):
        self.w.insert(tk.END, x)
        self.w.see(tk.END)

root = tk.Tk()
root.title(APP)
root.geometry("1080x650")
root.configure(bg="#020617")

tk.Label(
    root, text=APP,
    fg="#38bdf8", bg="#020617",
    font=("Consolas", 18, "bold")
).pack(pady=6)

t = tk.Entry(
    root, width=60,
    font=("Consolas", 12),
    bg="#020617", fg="white",
    insertbackground="white"
)
t.pack(pady=5)

frame = tk.Frame(root, bg="#020617")
frame.pack()

def btn(name, cmd, r, c):
    tk.Button(
        frame, text=name, command=cmd,
        bg="#0f172a", fg="#22c55e",
        font=("Consolas", 10),
        width=18, relief="flat"
    ).grid(row=r, column=c, padx=4, pady=4)

tools = [
    ("Nmap", nmap), ("RustScan", rustscan), ("Masscan", masscan),
    ("Whois", whois), ("DNSEnum", dnsenum), ("Nikto", nikto),
    ("Gobuster", gobuster), ("Headers", headers),
    ("Ping", ping), ("Traceroute", trace),
    ("MD5", md5), ("SHA256", sha),
    ("Tcpdump", tcpdump)
]

for i, (name, fn) in enumerate(tools):
    btn(name, fn, i // 3, i % 3)

box = scrolledtext.ScrolledText(
    root, bg="#020617", fg="#22c55e",
    font=("Consolas", 10),
    height=22, relief="flat"
)
box.pack(fill="both", expand=True, padx=10, pady=10)

output = Output(box)
root.mainloop()
