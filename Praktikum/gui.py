import tkinter as tk
from pda import PDA

# =====================================
# COLOR THEME
# =====================================

BG_COLOR = "#1E1E2E"
CARD_COLOR = "#313244"
TEXT_COLOR = "#CDD6F4"

SUCCESS_COLOR = "#A6E3A1"
ERROR_COLOR = "#F38BA8"

BUTTON_COLOR = "#89B4FA"
INPUT_COLOR = "#45475A"

# =====================================
# FUNCTIONS
# =====================================


def run_pda():

    string_input = entry.get().strip()

    if not string_input:

        result_label.config(
            text="Enter Input",
            fg=ERROR_COLOR
        )

        return

    pda = PDA()

    accepted, process_log, final_stack, push_count, pop_count = pda.process(
        string_input
    )

    text_log.delete("1.0", tk.END)
    text_log.insert(tk.END, process_log)
    text_log.see(tk.END)

    counter_label.config(
        text=f"PUSH : {push_count}\nPOP : {pop_count}"
    )

    if len(final_stack) == 0:

        stack_display = "TOP\n\n(empty)\n\nBOTTOM"

    else:

        stack_display = "TOP\n"

        for item in reversed(final_stack):

            stack_display += f"\n┌───┐\n│ {item} │\n└───┘"

        stack_display += "\n\nBOTTOM"

    stack_text.config(text=stack_display)

    if accepted:

        result_label.config(
            text="✓ ACCEPTED",
            fg=SUCCESS_COLOR
        )

        state_label.config(
            text="Current State : ACCEPT"
        )

    else:

        result_label.config(
            text="✗ REJECTED",
            fg=ERROR_COLOR
        )

        state_label.config(
            text="Current State : REJECT"
        )


def reset_app():

    entry.delete(0, tk.END)

    text_log.delete("1.0", tk.END)

    result_label.config(
        text="Waiting...",
        fg=TEXT_COLOR
    )

    state_label.config(
        text="Current State : q0"
    )

    stack_text.config(
        text="TOP\n\n(empty)\n\nBOTTOM"
    )

    counter_label.config(
        text="PUSH : 0\nPOP : 0"
    )
    
    entry.focus()

# =====================================
# WINDOW
# =====================================

root = tk.Tk()

root.title("Mesin PDA")

root.state("zoomed")

root.configure(bg=BG_COLOR)

# =====================================
# TITLE
# =====================================

title = tk.Label(
    root,
    text="Pushdown Automata Simulator",
    font=("Segoe UI", 24, "bold"),
    bg=BG_COLOR,
    fg=BUTTON_COLOR
)

title.pack(pady=20)

# =====================================
# MAIN FRAME
# =====================================

main_frame = tk.Frame(
    root,
    bg=BG_COLOR
)

main_frame.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=10
)

# =====================================
# LEFT PANEL
# =====================================

left_frame = tk.Frame(
    main_frame,
    bg=CARD_COLOR,
    padx=20,
    pady=20,
    width=290
)

left_frame.pack(
    side="left",
    fill="y",
    padx=10
)

left_frame.pack_propagate(False)

# =====================================
# INPUT
# =====================================

input_label = tk.Label(
    left_frame,
    text="Input String",
    font=("Segoe UI", 12, "bold"),
    bg=CARD_COLOR,
    fg=TEXT_COLOR
)

input_label.pack(anchor="w")

entry = tk.Entry(
    left_frame,
    width=28,
    font=("Segoe UI", 12),
    bg=INPUT_COLOR,
    fg="white",
    insertbackground="white",
    relief="flat"
)

entry.pack(pady=10)

entry.focus()

entry.bind(
    "<Return>",
    lambda event: run_pda()
)

# =====================================
# BUTTONS
# =====================================

process_btn = tk.Button(
    left_frame,
    text="▶ PROCESS",
    command=run_pda,
    bg=BUTTON_COLOR,
    fg="black",
    font=("Segoe UI", 11, "bold"),
    relief="flat",
    padx=10,
    pady=5,
    cursor="hand2"
)

process_btn.pack(pady=5)

reset_btn = tk.Button(
    left_frame,
    text="↺ RESET",
    command=reset_app,
    bg=ERROR_COLOR,
    fg="black",
    font=("Segoe UI", 11, "bold"),
    relief="flat",
    padx=10,
    pady=5,
    cursor="hand2"
)

reset_btn.pack(pady=5)

# =====================================
# RESULT
# =====================================

result_title = tk.Label(
    left_frame,
    text="Result",
    font=("Segoe UI", 12, "bold"),
    bg=CARD_COLOR,
    fg=TEXT_COLOR
)

result_title.pack(pady=(15, 5))

result_label = tk.Label(
    left_frame,
    text="Waiting...",
    font=("Segoe UI", 13, "bold"),
    bg=CARD_COLOR,
    fg=TEXT_COLOR
)

result_label.pack()

# =====================================
# STATE
# =====================================

state_label = tk.Label(
    left_frame,
    text="Current State : q0",
    font=("Segoe UI", 11),
    bg=CARD_COLOR,
    fg=TEXT_COLOR
)

state_label.pack(pady=5)

# =====================================
# COUNTER
# =====================================

counter_label = tk.Label(
    left_frame,
    text="PUSH : 0\nPOP : 0",
    font=("Segoe UI", 11, "bold"),
    bg=CARD_COLOR,
    fg=TEXT_COLOR
)

counter_label.pack(pady=(8, 10))

# =====================================
# STACK VISUALIZATION
# =====================================

stack_title = tk.Label(
    left_frame,
    text="Stack Visualization",
    font=("Segoe UI", 11, "bold"),
    bg=CARD_COLOR,
    fg=TEXT_COLOR
)

stack_title.pack(pady=(10, 5))

stack_text = tk.Label(
    left_frame,
    text="TOP\n\n(empty)\n\nBOTTOM",
    justify="center",
    font=("Consolas", 10, "bold"),
    bg="#11111B",
    fg=SUCCESS_COLOR,
    width=12,
    height=6
)

stack_text.pack(pady=8)

# =====================================
# PDA DIAGRAM
# =====================================

diagram_title = tk.Label(
    left_frame,
    text="PDA Diagram",
    font=("Segoe UI", 11, "bold"),
    bg=CARD_COLOR,
    fg=TEXT_COLOR
)

diagram_title.pack(pady=(15, 5))

diagram_label = tk.Label(
    left_frame,
    text="""
q0 --a/PUSH--> q0
q0 --b/POP--> q1
q1 --b/POP--> q1
""",
    justify="left",
    font=("Consolas", 9),
    bg=CARD_COLOR,
    fg="#BAC2DE"
)

diagram_label.pack()

# =====================================
# RIGHT PANEL
# =====================================

right_frame = tk.Frame(
    main_frame,
    bg=CARD_COLOR,
    padx=20,
    pady=20
)

right_frame.pack(
    side="right",
    fill="both",
    expand=True
)

log_title = tk.Label(
    right_frame,
    text="Process Log",
    font=("Segoe UI", 18, "bold"),
    bg=CARD_COLOR,
    fg=TEXT_COLOR
)

log_title.pack(pady=(0, 10))

log_frame = tk.Frame(
    right_frame,
    bg=CARD_COLOR
)

log_frame.pack(
    fill="both",
    expand=True
)

scrollbar = tk.Scrollbar(
    log_frame
)

scrollbar.pack(
    side="right",
    fill="y"
)

text_log = tk.Text(
    log_frame,
    bg="#11111B",
    fg=TEXT_COLOR,
    insertbackground="white",
    font=("Consolas", 11),
    relief="flat",
    yscrollcommand=scrollbar.set
)

text_log.pack(
    side="left",
    fill="both",
    expand=True
)

scrollbar.config(
    command=text_log.yview
)

# =====================================
# FOOTER
# =====================================

footer = tk.Label(
    root,
    text="Praktikum Otomata • Pushdown Automata Simulator • L = { aⁿ bⁿ | n ≥ 1 }",
    font=("Segoe UI", 9),
    bg=BG_COLOR,
    fg="#7F849C"
)

footer.pack(side="bottom", pady=8)

# =====================================
# START
# =====================================

root.mainloop()