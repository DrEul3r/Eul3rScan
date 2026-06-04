import socket
import tkinter as tk
from tkinter import scrolledtext

def scan_ports():
    target = entry.get()
    output.delete(1.0, tk.END)

    common_ports = [21, 22, 23, 25, 53, 80, 110, 139, 143, 443, 445, 8080]

    output.insert(tk.END, f"Scanning {target}...\n\n")

    for port in common_ports:
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(0.5)

            result = sock.connect_ex((target, port))

            if result == 0:
                output.insert(tk.END, f"[OPEN] Port {port}\n")
            else:
                output.insert(tk.END, f"[CLOSED] Port {port}\n")

            sock.close()

        except Exception as e:
            output.insert(tk.END, f"Error: {e}\n")

root = tk.Tk()
root.title("Port Scanner")
root.geometry("500x400")

created = tk.Label(root, text="Created by: Dr.Eul3r")
created.pack()
label = tk.Label(root, text="Enter IP Address:")
label.pack()

entry = tk.Entry(root, width=30)
entry.pack()

scan_btn = tk.Button(root, text="Scan Ports", command=scan_ports)
scan_btn.pack()

output = scrolledtext.ScrolledText(root, width=60, height=20)
output.pack()

root.mainloop() 