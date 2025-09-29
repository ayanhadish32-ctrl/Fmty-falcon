import tkinter as tk

SETS = {
    "Syntax City": {
        "desc": "Neon skyscrapers shaped like code blocks, bustling with data-avatars.",
        "color": "#39FF14"
    },
    "Bitforest": {
        "desc": "Binary trees, pixel wildlife, and glitching clearings.",
        "color": "#00BFFF"
    },
    "Looping Lake": {
        "desc": "A lake whose waves repeat patterns endlessly—watch for code loops!",
        "color": "#8A2BE2"
    },
    "Nullspace": {
        "desc": "An eerie void, reality undefined. Ghostly exceptions linger.",
        "color": "#222222"
    }
}

class TooQieSetApp:
    def __init__(self, root):
        self.root = root
        self.root.title("tooQie: Set Selector")
        self.set_var = tk.StringVar(value="Syntax City")

        self.set_menu = tk.OptionMenu(root, self.set_var, *SETS.keys(), command=self.update_set)
        self.set_menu.pack(pady=10)

        self.canvas = tk.Canvas(root, width=400, height=200, bg="#222")
        self.canvas.pack()

        self.desc_label = tk.Label(root, text="", fg="white", bg="#222", font=("Consolas", 12))
        self.desc_label.pack(fill="both")

        self.update_set(self.set_var.get())

    def update_set(self, set_name):
        self.canvas.delete("all")
        set_info = SETS[set_name]
        color = set_info["color"]
        self.desc_label.config(text=set_info["desc"], bg="#222")

        # Simple graphics for each set
        if set_name == "Syntax City":
            for i in range(5):
                x = 50 + i*60
                self.canvas.create_rectangle(x, 120, x+40, 200, fill=color, outline="#222")
                self.canvas.create_text(x+20, 110, text="{ }", fill="white", font=("Consolas", 14))
        elif set_name == "Bitforest":
            for i in range(7):
                x = 30 + i*50
                self.canvas.create_oval(x, 150, x+30, 185, fill=color, outline="#222")
                self.canvas.create_text(x+15, 140, text="1", fill="#fff", font=("Consolas", 12))
        elif set_name == "Looping Lake":
            for i in range(0, 400, 40):
                self.canvas.create_arc(i, 100, i+60, 200, start=0, extent=180, fill=color, outline="#222")
        elif set_name == "Nullspace":
            self.canvas.create_oval(120, 50, 280, 170, fill="#111", outline=color, width=4)
            self.canvas.create_text(200, 110, text="null", fill=color, font=("Consolas", 30, "bold"))

if __name__ == "__main__":
    root = tk.Tk()
    root.configure(bg="#222")
    app = TooQieSetApp(root)
    root.mainloop()