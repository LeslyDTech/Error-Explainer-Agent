import tkinter as tk
from tkinter import scrolledtext, messagebox
import threading
from agent import ask_ai
 
# ── Color palette ──
BG_DARK    = "#0a0a0f"
BG_CARD    = "#12121a"
BG_INPUT   = "#1a1a26"
ACCENT     = "#7c6af7"
ACCENT_HOV = "#6355d4"
BORDER     = "#2a2a3d"
TEXT       = "#eaeaf5"
TEXT_DIM   = "#6b6b8a"
GREEN      = "#4ade80"
RED        = "#f87171"
 
 
# ══════════════════════════════════
#  WINDOW SETUP
# ══════════════════════════════════
app = tk.Tk()
app.title("Bug Explainer")
app.geometry("860x660")
app.configure(bg=BG_DARK)
app.resizable(True, True)
 
 
# ══════════════════════════════════
#  HEADER
# ══════════════════════════════════
header = tk.Frame(app, bg=BG_DARK, pady=20)
header.pack(fill="x", padx=30)
 
tk.Label(
    header,
    text="🐛  Bug Explainer",
    font=("Courier New", 22, "bold"),
    fg=ACCENT, bg=BG_DARK
).pack(side="left")
 
tk.Label(
    header,
    text="powered by GitHub Models",
    font=("Courier New", 9),
    fg=TEXT_DIM, bg=BG_DARK
).pack(side="left", padx=12, pady=6)
 
status_lbl = tk.Label(
    header,
    text="● ready",
    font=("Courier New", 9),
    fg=GREEN, bg=BG_DARK
)
status_lbl.pack(side="right")
 
tk.Frame(app, bg=BORDER, height=1).pack(fill="x", padx=30)
 
 
# ══════════════════════════════════
#  INPUT CARD
# ══════════════════════════════════
input_card = tk.Frame(app, bg=BG_CARD, bd=0, highlightthickness=1,
                      highlightbackground=BORDER)
input_card.pack(fill="x", padx=30, pady=(18, 0))
 
tk.Label(
    input_card,
    text="PASTE YOUR BUG OR ERROR",
    font=("Courier New", 8, "bold"),
    fg=TEXT_DIM, bg=BG_CARD,
    pady=10, padx=16
).pack(anchor="w")
 
tk.Frame(input_card, bg=BORDER, height=1).pack(fill="x")
 
input_box = scrolledtext.ScrolledText(
    input_card,
    height=7,
    bg=BG_INPUT, fg=TEXT,
    font=("Courier New", 11),
    relief="flat", bd=0,
    insertbackground=ACCENT,
    selectbackground=ACCENT,
    padx=16, pady=12,
)
input_box.pack(fill="x")
 
 
# ══════════════════════════════════
#  BUTTON ROW
# ══════════════════════════════════
btn_row = tk.Frame(app, bg=BG_DARK)
btn_row.pack(fill="x", padx=30, pady=14)
 
def on_hover(e):
    explain_btn.config(bg=ACCENT_HOV)
 
def on_leave(e):
    explain_btn.config(bg=ACCENT)
 
explain_btn = tk.Button(
    btn_row,
    text="⚡  Explain This Bug",
    font=("Courier New", 11, "bold"),
    fg="white", bg=ACCENT,
    activeforeground="white", activebackground=ACCENT_HOV,
    relief="flat", bd=0,
    padx=28, pady=10,
    cursor="hand2",
    command=lambda: threading.Thread(target=run_ai, daemon=True).start()
)
explain_btn.pack(side="left")
explain_btn.bind("<Enter>", on_hover)
explain_btn.bind("<Leave>", on_leave)
 
clear_btn = tk.Button(
    btn_row,
    text="Clear",
    font=("Courier New", 10),
    fg=TEXT_DIM, bg=BG_DARK,
    activeforeground=TEXT, activebackground=BG_CARD,
    relief="flat", bd=0,
    padx=16, pady=10,
    cursor="hand2",
    command=lambda: [
        input_box.delete("1.0", tk.END),
        output_box.config(state="normal"),
        output_box.delete("1.0", tk.END),
        output_box.config(state="disabled"),
        status_lbl.config(text="● ready", fg=GREEN),
    ]
)
clear_btn.pack(side="left", padx=(10, 0))
 
loading_lbl = tk.Label(
    btn_row, text="",
    font=("Courier New", 10),
    fg=ACCENT, bg=BG_DARK
)
loading_lbl.pack(side="left", padx=(14, 0))
 
 
# ══════════════════════════════════
#  OUTPUT CARD
# ══════════════════════════════════
output_card = tk.Frame(app, bg=BG_CARD, bd=0, highlightthickness=1,
                       highlightbackground=BORDER)
output_card.pack(fill="both", expand=True, padx=30, pady=(0, 24))
 
out_header = tk.Frame(output_card, bg=BG_CARD)
out_header.pack(fill="x")
 
tk.Label(
    out_header,
    text="EXPLANATION",
    font=("Courier New", 8, "bold"),
    fg=TEXT_DIM, bg=BG_CARD,
    pady=10, padx=16
).pack(side="left")
 
def copy_output():
    text = output_box.get("1.0", tk.END).strip()
    if text:
        app.clipboard_clear()
        app.clipboard_append(text)
        status_lbl.config(text="● copied!", fg=GREEN)
        app.after(2000, lambda: status_lbl.config(text="● ready", fg=GREEN))
 
tk.Button(
    out_header,
    text="Copy",
    font=("Courier New", 8),
    fg=TEXT_DIM, bg=BG_CARD,
    activeforeground=TEXT, activebackground=BORDER,
    relief="flat", bd=0,
    padx=12, pady=8,
    cursor="hand2",
    command=copy_output
).pack(side="right", padx=6)
 
tk.Frame(output_card, bg=BORDER, height=1).pack(fill="x")
 
output_box = scrolledtext.ScrolledText(
    output_card,
    bg=BG_CARD, fg=TEXT,
    font=("Courier New", 11),
    relief="flat", bd=0,
    state="disabled",
    padx=16, pady=14,
    selectbackground=ACCENT,
)
output_box.pack(fill="both", expand=True)
 
 
# ══════════════════════════════════
#  AI LOGIC
# ══════════════════════════════════
def run_ai():
    bug = input_box.get("1.0", tk.END).strip()
 
    if not bug:
        messagebox.showwarning("Empty", "Paste a bug first!")
        return
 
    app.after(0, lambda: explain_btn.config(state="disabled", bg=ACCENT_HOV))
    app.after(0, lambda: loading_lbl.config(text="⏳ thinking..."))
    app.after(0, lambda: status_lbl.config(text="● working...", fg=ACCENT))
    app.after(0, lambda: [
        output_box.config(state="normal"),
        output_box.delete("1.0", tk.END),
        output_box.config(state="disabled"),
    ])
 
    try:
        result = ask_ai(bug)
        app.after(0, lambda: show_result(result))
    except Exception as e:
        error_msg = str(e)
        app.after(0, lambda: show_error(error_msg))
 
 

 
def show_result(text):
    output_box.config(state="normal")
    output_box.insert(tk.END, text)
    output_box.config(state="disabled")
    explain_btn.config(state="normal", bg=ACCENT)
    loading_lbl.config(text="")
    status_lbl.config(text="● done", fg=GREEN)
 
 
def show_error(error):
    output_box.config(state="normal")
    output_box.insert(tk.END, f"Error: {error}")
    output_box.config(state="disabled")
    explain_btn.config(state="normal", bg=ACCENT)
    loading_lbl.config(text="")
    status_lbl.config(text="● error", fg=RED)
 
 
# ── Start ──
app.mainloop()