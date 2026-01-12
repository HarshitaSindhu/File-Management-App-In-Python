import os
import tkinter as tk
from tkinter import ttk

# ---------------- ROOT ---------------- #
root = tk.Tk()
root.title("File Management App")
root.geometry("740x540")
root.configure(bg="#eef2ff")
root.resizable(False, False)

# ---------------- STYLE ---------------- #
style = ttk.Style()
style.theme_use("clam")

style.configure("Card.TFrame", background="#ffffff")

style.configure(
    "Title.TLabel",
    font=("Segoe UI", 20, "bold"),
    background="#ffffff",
    foreground="#1e293b"
)

style.configure(
    "TLabel",
    font=("Segoe UI", 11),
    background="#ffffff",
    foreground="#334155"
)

style.configure(
    "Primary.TButton",
    font=("Segoe UI", 11, "bold"),
    padding=8,
    background="#4f46e5",
    foreground="white"
)

style.map(
    "Primary.TButton",
    background=[("active", "#4338ca")]
)

style.configure(
    "Success.TButton",
    font=("Segoe UI", 11, "bold"),
    padding=8,
    background="#059669",
    foreground="white"
)

style.map(
    "Success.TButton",
    background=[("active", "#047857")]
)

style.configure(
    "Danger.TButton",
    font=("Segoe UI", 11, "bold"),
    padding=8,
    background="#dc2626",
    foreground="white"
)

style.map(
    "Danger.TButton",
    background=[("active", "#b91c1c")]
)

# ---------------- CARD ---------------- #
card = ttk.Frame(root, style="Card.TFrame", padding=30)
card.place(relx=0.5, rely=0.5, anchor="center")

# ---------------- OUTPUT ---------------- #
output = tk.StringVar()

def show(msg):
    output.set(msg)

# ---------------- FILE FUNCTIONS ---------------- #
def create_file():
    filename = entry_file.get()
    try:
        with open(filename, 'x'):
            show(f"✅ File '{filename}' created successfully")
    except FileExistsError:
        show("❌ File already exists")
    except:
        show("❌ Error creating file")

def view_all():
    files = os.listdir()
    show("📄 Files:\n" + "\n".join(files) if files else "📂 No files found")

def delete_file():
    filename = entry_file.get()
    try:
        os.remove(filename)
        show(f"🗑️ '{filename}' deleted successfully")
    except FileNotFoundError:
        show("❌ File not found")
    except:
        show("❌ Error deleting file")

def read_file():
    filename = entry_file.get()
    try:
        with open(filename, 'r') as f:
            show(f"📖 Content of {filename}:\n\n{f.read()}")
    except FileNotFoundError:
        show("❌ File not found")
    except:
        show("❌ Error reading file")

def edit_file():
    filename = entry_file.get()
    content = entry_content.get("1.0", tk.END).strip()
    try:
        with open(filename, 'a') as f:
            f.write(content + "\n")
        show(f"✏️ File '{filename}' updated successfully")
    except FileNotFoundError:
        show("❌ File not found")
    except:
        show("❌ Error editing file")

# ---------------- UI ---------------- #
ttk.Label(card, text="File Management App", style="Title.TLabel").grid(
    row=0, column=0, columnspan=3, pady=(0, 20)
)

ttk.Label(card, text="File Name").grid(row=1, column=0, sticky="w")
entry_file = ttk.Entry(card, width=42)
entry_file.grid(row=1, column=1, columnspan=2, pady=6)

ttk.Label(card, text="File Content (for edit)").grid(row=2, column=0, sticky="nw")
entry_content = tk.Text(
    card,
    width=42,
    height=4,
    font=("Segoe UI", 10),
    bg="#f8fafc",
    fg="#0f172a",
    relief="solid",
    borderwidth=1
)
entry_content.grid(row=2, column=1, columnspan=2, pady=6)

# ---------------- BUTTONS ---------------- #
ttk.Button(card, text="Create File", style="Primary.TButton", command=create_file)\
    .grid(row=3, column=0, pady=12)

ttk.Button(card, text="View Files", style="Success.TButton", command=view_all)\
    .grid(row=3, column=1)

ttk.Button(card, text="Delete File", style="Danger.TButton", command=delete_file)\
    .grid(row=3, column=2)

ttk.Button(card, text="Read File", style="Primary.TButton", command=read_file)\
    .grid(row=4, column=0, pady=5)

ttk.Button(card, text="Edit File", style="Success.TButton", command=edit_file)\
    .grid(row=4, column=1)

# ---------------- OUTPUT ---------------- #
ttk.Label(card, text="Output").grid(row=5, column=0, sticky="w", pady=(15, 0))

output_box = tk.Text(
    card,
    height=8,
    width=62,
    font=("Consolas", 11),
    bg="#0f172a",
    fg="#e5e7eb",
    relief="solid",
    borderwidth=1
)
output_box.grid(row=6, column=0, columnspan=3, pady=6)

def update_output(*args):
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, output.get())

output.trace_add("write", update_output)

root.mainloop()
