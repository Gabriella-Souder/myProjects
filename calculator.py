import tkinter as tk
from tkinter import ttk
from tkmacosx import Button
import re
import random

# --- COLOR PALETTE ---
BG_COLOR = "#DEC3B3"
DISPLAY_BG = "#D2DCE4"
NUM_BTN_BG = "#E7EBEE"
OP_BTN_BG = "#E5D6CE"
CLEAR_BTN_BG = "#F8F2EF"
TEXT_COLOR = "#8bc0a7"

# --- LOGIC FUNCTIONS ---
gradient_colors = ["#FF9AA2", "#FFB7B2", "#FFDAC1", "#E2F0CB", "#B5EAD7", "#C7CEEA"]
gradient_idx = 0
gradient_id = None

def start_gradient():
    global gradient_idx, gradient_id
    color = gradient_colors[gradient_idx]
    
    # Update all displays
    display.configure(readonlybackground=color)
    bin_display.configure(readonlybackground=color)
    egg_display.configure(readonlybackground=color)
    
    gradient_idx = (gradient_idx + 1) % len(gradient_colors)
    gradient_id = root.after(150, start_gradient)

def stop_gradient():
    global gradient_id
    if gradient_id is not None:
        root.after_cancel(gradient_id)
        gradient_id = None

def apply_theme(main_bg, disp_bg, num_bg, op_bg, clear_bg, text_c):
    stop_gradient()
    
    # Update main window and all tab backgrounds
    root.configure(bg=main_bg)
    tab_standard.configure(bg=main_bg)
    tab_binary.configure(bg=main_bg)
    tab_eggs.configure(bg=main_bg)
    
    # Update all display screens
    display.configure(readonlybackground=disp_bg, fg=text_c)
    bin_display.configure(readonlybackground=disp_bg, fg=text_c)
    egg_display.configure(readonlybackground=disp_bg, fg=text_c)
    
    # Update history sidebar
    history_frame.configure(bg=main_bg)
    history_label.configure(bg=main_bg, fg=text_c)
    history_list.configure(bg=disp_bg, fg=text_c)
    
    # Loop through all three dictionaries to update all buttons in all tabs
    for b_dict in [buttons_dict, bin_buttons_dict, egg_buttons_dict]:
        for char, btn in b_dict.items():
            if char == "C" or char == "Clear":
                new_bg = clear_bg
            elif char in ["/", "*", "-", "+", "="]:
                new_bg = op_bg
            else:
                new_bg = num_bg
                
            btn.configure(bg=new_bg, fg=text_c, activebackground=text_c, activeforeground=new_bg)
            btn.bind("<Enter>", lambda event, b=new_bg, t=text_c: event.widget.config(bg=t, fg=b))
            btn.bind("<Leave>", lambda event, b=new_bg, t=text_c: event.widget.config(bg=b, fg=t))

def on_button_click(value):
    current = display_var.get()
    if value == "C":
        stop_gradient()
        display.configure(readonlybackground=DISPLAY_BG)
        display_var.set("")
    elif value == "=":
        try:
            safe_expr = re.sub(r'([0-9\.]+)\(', r'\1*(', current) 
            safe_expr = re.sub(r'\)([0-9\.]+)', r')*\1', safe_expr) 
            safe_expr = re.sub(r'\)\(', r')*(', safe_expr) 
            
            result = str(eval(safe_expr))
            history_list.insert(tk.END, f"{current} = {result}")
            history_list.yview(tk.END) 
            
            stop_gradient()
            is_divisible_by_3 = False
            try:
                val = float(result)
                if val != 0 and val % 3 == 0:
                    is_divisible_by_3 = True
            except ValueError:
                pass

            if result == "404":
                display_var.set("Not Found")
                apply_theme("#000000", "#111111", "#000000", "#002200", "#003300", "#00FF00")
            elif result == "80085":
                display_var.set(result)
                apply_theme("#2D1B4E", "#1A0B2E", "#FF2A6D", "#05D9E8", "#01FFE5", "#FFFFFF")
            elif result == "0":
                display_var.set(result)
                apply_theme(BG_COLOR, DISPLAY_BG, NUM_BTN_BG, OP_BTN_BG, CLEAR_BTN_BG, TEXT_COLOR)
            elif is_divisible_by_3:
                display_var.set(result)
                start_gradient()
            else:
                display_var.set(result)
                display.configure(readonlybackground=DISPLAY_BG)
                
        except Exception:
            display_var.set("Error")
            
    else:
        stop_gradient()
        if current in ["Error", "Not Found"]:
            display_var.set(value)
            display.configure(readonlybackground=DISPLAY_BG)
        else:
            display_var.set(current + value)

def on_binary_click(value):
    current = bin_display_var.get()
    if value == "C":
        stop_gradient()
        bin_display.configure(readonlybackground=DISPLAY_BG)
        bin_display_var.set("")
    elif value == "=":
        try:
            def bin_repl(match):
                return str(int(match.group(0), 2))
            
            decimal_expr = re.sub(r'[01]+', bin_repl, current)
            decimal_result = str(int(eval(decimal_expr)))
            
            history_list.insert(tk.END, f"{current} (Bin) = {decimal_result} (Dec)")
            history_list.yview(tk.END)
            
            stop_gradient()
            is_divisible_by_3 = False
            try:
                val = float(decimal_result)
                if val != 0 and val % 3 == 0:
                    is_divisible_by_3 = True
            except ValueError:
                pass

            if decimal_result == "404":
                bin_display_var.set("Not Found")
                apply_theme("#000000", "#111111", "#000000", "#002200", "#003300", "#00FF00")
            elif decimal_result == "80085":
                bin_display_var.set(decimal_result)
                apply_theme("#2D1B4E", "#1A0B2E", "#FF2A6D", "#05D9E8", "#01FFE5", "#FFFFFF")
            elif decimal_result == "0":
                bin_display_var.set(decimal_result)
                apply_theme(BG_COLOR, DISPLAY_BG, NUM_BTN_BG, OP_BTN_BG, CLEAR_BTN_BG, TEXT_COLOR)
            elif is_divisible_by_3:
                bin_display_var.set(decimal_result)
                start_gradient()
            else:
                bin_display_var.set(decimal_result)
                bin_display.configure(readonlybackground=DISPLAY_BG)
                
        except Exception:
            bin_display_var.set("Error")
    else:
        stop_gradient()
        if current in ["Error", "Not Found"]:
            bin_display_var.set(value)
            bin_display.configure(readonlybackground=DISPLAY_BG)
        else:
            bin_display_var.set(current + value)

def on_egg_click(value):
    stop_gradient()
    
    if value == "Matrix":
        egg_display_var.set("Wake up...")
        apply_theme("#000000", "#111111", "#000000", "#002200", "#003300", "#00FF00")
    elif value == "Synth":
        egg_display_var.set("RADICAL")
        apply_theme("#2D1B4E", "#1A0B2E", "#FF2A6D", "#05D9E8", "#01FFE5", "#FFFFFF")
    elif value == "Ocean":
        egg_display_var.set("Splish Splash")
        apply_theme("#003049", "#005073", "#1D70A2", "#71C7EC", "#1EBBD7", "#FFFFFF")
    elif value == "Rhody":
        egg_display_var.set("Go Rams!")
        # URI Navy and Keel Blue
        apply_theme("#002147", "#00142C", "#68ABE8", "#428bca", "#FFFFFF", "#FFFFFF") 
    elif value == "Flutter":
        egg_display_var.set("Widgets!")
        apply_theme("#FFFFFF", "#E0E0E0", "#02569B", "#0175C2", "#13B9FD", "#000000")
    elif value == "Rust":
        egg_display_var.set("Crab Mode")
        apply_theme("#2A2422", "#1F1A19", "#B7410E", "#E65A12", "#DEA584", "#FFFFFF")
    elif value == "Rainbow":
        egg_display_var.set("Colors!")
        start_gradient()
    elif value == "Pastel":
        egg_display_var.set("Ah, peace.")
        apply_theme(BG_COLOR, DISPLAY_BG, NUM_BTN_BG, OP_BTN_BG, CLEAR_BTN_BG, TEXT_COLOR)
    elif value == "Flip Text":
        current = display_var.get() # Flips whatever is on the Standard screen
        egg_display_var.set(current[::-1] if current else "txet on")
    elif value == "Roll D20":
        egg_display_var.set(f"Rolled a {random.randint(1, 20)}")
    elif value == "8-Ball":
        responses = ["Yes", "No", "Maybe", "Ask Again", "Definitely"]
        egg_display_var.set(random.choice(responses))
    elif value == "Pi":
        egg_display_var.set("3.14159265359")
    elif value == "Game":
        egg_display_var.set("You lost;)")
    elif value == "Hello":
        egg_display_var.set("World!")
    elif value == "Code":
        egg_display_var.set("while(True): code()")
    elif value == "Clear":
        # Clear all screens and revert theme
        egg_display_var.set("")
        display_var.set("")
        bin_display_var.set("")
        apply_theme(BG_COLOR, DISPLAY_BG, NUM_BTN_BG, OP_BTN_BG, CLEAR_BTN_BG, TEXT_COLOR)

def handle_keypress(event):
    char = event.char
    keysym = event.keysym
    current_tab = notebook.tab(notebook.select(), "text")
    
    if keysym in ("Return", "KP_Enter"):
        if current_tab == "Standard": on_button_click("=")
        elif current_tab == "Binary": on_binary_click("=")
    elif keysym == "BackSpace":
        if current_tab == "Standard": on_button_click("C")
        elif current_tab == "Binary": on_binary_click("C")
        elif current_tab == "Easter Eggs": on_egg_click("Clear")
    elif current_tab == "Standard" and char in "0123456789/*-+.":
        on_button_click(char)
    elif current_tab == "Binary" and char in "01/*-+":
        on_binary_click(char)

def recall_memory(event):
    if history_list.curselection():
        selection = history_list.get(history_list.curselection())
        past_result = selection.split(" = ")[1]
        
        current_tab = notebook.tab(notebook.select(), "text")
        if current_tab == "Standard":
            display_var.set(past_result.replace(" (Dec)", ""))
        elif current_tab == "Binary":
            clean_result = past_result.replace(" (Dec)", "")
            bin_display_var.set(clean_result)


# --- UI SETUP ---
root = tk.Tk()
root.title("Python Calculator")
root.geometry("520x400") # Expanded slightly for wider egg button text
root.resizable(False, False)
root.configure(bg=BG_COLOR)

# Dictionaries to track buttons for themes
buttons_dict = {}
bin_buttons_dict = {}
egg_buttons_dict = {}

# --- HISTORY CACHE ---
history_frame = tk.Frame(root, bg=BG_COLOR)
history_frame.grid(row=0, column=1, sticky="nsew", padx=(0, 10), pady=20)

history_label = tk.Label(history_frame, text="History Cache", bg=BG_COLOR, fg=TEXT_COLOR, font=("Arial", 14, "bold"))
history_label.pack(anchor="w", pady=(0, 5))

history_list = tk.Listbox(
    history_frame, 
    bg=DISPLAY_BG, 
    fg="#000000",
    font=("Arial", 12), 
    relief="flat", 
    highlightthickness=0,
    bd=5
)
history_list.pack(fill="both", expand=True)
history_list.bind("<<ListboxSelect>>", recall_memory)

# --- NOTEBOOK (Tabs) ---
style = ttk.Style()
style.theme_use('default')
style.configure('TNotebook.Tab', background=BG_COLOR, foreground=TEXT_COLOR, font=('Arial', 12, 'bold'))
style.map('TNotebook.Tab', background=[('selected', DISPLAY_BG)])
style.configure('TNotebook', background=BG_COLOR, borderwidth=0)

notebook = ttk.Notebook(root)
notebook.grid(row=0, column=0, sticky="nsew", padx=10, pady=20)

tab_standard = tk.Frame(notebook, bg=BG_COLOR)
tab_binary = tk.Frame(notebook, bg=BG_COLOR)
tab_eggs = tk.Frame(notebook, bg=BG_COLOR) # Third Tab

notebook.add(tab_standard, text="Standard")
notebook.add(tab_binary, text="Binary")
notebook.add(tab_eggs, text="Easter Eggs")

# --- TAB 1: STANDARD CALCULATOR ---
display_var = tk.StringVar()
display = tk.Entry(
    tab_standard,
    textvariable=display_var,
    font=("Arial", 24),
    bd=10,
    relief="flat",
    justify="right",
    state="readonly",
    readonlybackground=DISPLAY_BG,
    fg=TEXT_COLOR
)
display.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky="nsew")

buttons = [
    ["C", "(", ")", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["00", "0", ".", "="]
]

for r, row in enumerate(buttons, start=1):
    for c, char in enumerate(row):
        if char == "C":
            btn_bg = CLEAR_BTN_BG
        elif char in ["/", "*", "-", "+", "="]:
            btn_bg = OP_BTN_BG
        else:
            btn_bg = NUM_BTN_BG

        btn = Button(
            tab_standard,
            text=char,
            font=("Arial", 18),
            bg=btn_bg,
            fg=TEXT_COLOR,
            activebackground=TEXT_COLOR,
            activeforeground=btn_bg,
            borderless=1,
            command=lambda ch=char: on_button_click(ch),
        )
        
        btn.bind("<Enter>", lambda event, orig_bg=btn_bg: event.widget.config(bg=TEXT_COLOR, fg=orig_bg))
        btn.bind("<Leave>", lambda event, orig_bg=btn_bg: event.widget.config(bg=orig_bg, fg=TEXT_COLOR))
        
        btn.grid(row=r, column=c, sticky="nsew", padx=5, pady=5)
        buttons_dict[char] = btn

for i in range(6): 
    tab_standard.grid_rowconfigure(i, weight=1)
for i in range(4):
    tab_standard.grid_columnconfigure(i, weight=1)

# --- TAB 2: BINARY CALCULATOR ---
bin_display_var = tk.StringVar()
bin_display = tk.Entry(
    tab_binary,
    textvariable=bin_display_var,
    font=("Arial", 24),
    bd=10,
    relief="flat",
    justify="right",
    state="readonly",
    readonlybackground=DISPLAY_BG,
    fg=TEXT_COLOR
)
bin_display.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky="nsew")

bin_buttons = [
    ["C", "/", "*", "-"],
    ["0", "1", "+", "="]
]

for r, row in enumerate(bin_buttons, start=1):
    for c, char in enumerate(row):
        if char == "C":
            btn_bg = CLEAR_BTN_BG
        elif char in ["/", "*", "-", "+", "="]:
            btn_bg = OP_BTN_BG
        else:
            btn_bg = NUM_BTN_BG

        bin_btn = Button(
            tab_binary,
            text=char,
            font=("Arial", 18),
            bg=btn_bg,
            fg=TEXT_COLOR,
            activebackground=TEXT_COLOR,
            activeforeground=btn_bg,
            borderless=1,
            command=lambda ch=char: on_binary_click(ch),
        )
        
        bin_btn.bind("<Enter>", lambda event, orig_bg=btn_bg: event.widget.config(bg=TEXT_COLOR, fg=orig_bg))
        bin_btn.bind("<Leave>", lambda event, orig_bg=btn_bg: event.widget.config(bg=orig_bg, fg=TEXT_COLOR))
        
        bin_btn.grid(row=r, column=c, sticky="nsew", padx=5, pady=5)
        bin_buttons_dict[char] = bin_btn 

for i in range(3): 
    tab_binary.grid_rowconfigure(i, weight=1)
for i in range(4):
    tab_binary.grid_columnconfigure(i, weight=1)

# --- TAB 3: EASTER EGGS ---
egg_display_var = tk.StringVar()
egg_display = tk.Entry(
    tab_eggs,
    textvariable=egg_display_var,
    font=("Arial", 24),
    bd=10,
    relief="flat",
    justify="center",
    state="readonly",
    readonlybackground=DISPLAY_BG,
    fg=TEXT_COLOR
)
egg_display.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky="nsew")

egg_buttons = [
    ["Matrix", "Synth", "Ocean", "Rhody"],
    ["Flutter", "Rust", "Rainbow", "Pastel"],
    ["Flip Text", "Roll D20", "8-Ball", "Pi"],
    ["Game", "Hello", "Code", "Clear"]
]

for r, row in enumerate(egg_buttons, start=1):
    for c, char in enumerate(row):
        # Default all to numbers background except Clear
        btn_bg = CLEAR_BTN_BG if char == "Clear" else NUM_BTN_BG

        egg_btn = Button(
            tab_eggs,
            text=char,
            font=("Arial", 13, "bold"), # Slightly smaller font to fit longer words
            bg=btn_bg,
            fg=TEXT_COLOR,
            activebackground=TEXT_COLOR,
            activeforeground=btn_bg,
            borderless=1,
            command=lambda ch=char: on_egg_click(ch),
        )
        
        egg_btn.bind("<Enter>", lambda event, orig_bg=btn_bg: event.widget.config(bg=TEXT_COLOR, fg=orig_bg))
        egg_btn.bind("<Leave>", lambda event, orig_bg=btn_bg: event.widget.config(bg=orig_bg, fg=TEXT_COLOR))
        
        egg_btn.grid(row=r, column=c, sticky="nsew", padx=5, pady=5)
        egg_buttons_dict[char] = egg_btn 

for i in range(5): 
    tab_eggs.grid_rowconfigure(i, weight=1)
for i in range(4):
    tab_eggs.grid_columnconfigure(i, weight=1)

# Main Window Grid Config
root.grid_rowconfigure(0, weight=1)
root.grid_columnconfigure(0, weight=3)
root.grid_columnconfigure(1, weight=1)

root.bind("<Key>", handle_keypress)

root.mainloop()