import tkinter as tk
from tkinter import messagebox

FILE_NAME = "questions.txt"

# ---------------- THEME PALETTES ---------------- #
THEMES = {
    "light": {
        "bg": "#f8f9fa",          # Off-white / light gray
        "card_bg": "#ffffff",     # Pure white for containers
        "text": "#212529",         # Dark charcoal
        "text_muted": "#6c757d",   # Medium gray
        "primary": "#4f46e5",      # Indigo Accent
        "success": "#10b981",      # Emerald Green
        "danger": "#ef4444",       # Rose Red
        "secondary": "#64748b",    # Slate Gray
        "entry_bg": "#f1f5f9"      # Very light blue-gray
    },
    "dark": {
        "bg": "#0f172a",          # Slate 900
        "card_bg": "#1e293b",     # Slate 800
        "text": "#f8fafc",         # Slate 50
        "text_muted": "#94a3b8",   # Slate 400
        "primary": "#6366f1",      # Lighter Indigo
        "success": "#10b981",      # Emerald Green
        "danger": "#f43f5e",       # Bright Rose
        "secondary": "#475569",    # Slate 600
        "entry_bg": "#334155"      # Slate 700
    }
}

class QuestionApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Quiz Studio")
        self.root.geometry("650x550")
        
        # Default theme state
        self.current_theme = "light"
        
        # Create Main Structural Frame
        self.main_frame = tk.Frame(root)
        self.main_frame.pack(fill="both", expand=True)

        # Track what page type is currently drawing to repaint correctly during theme toggles
        self.current_view = "welcome"
        
        # Apply initial theme configurations and launch
        self.apply_theme_styles()
        self.build_welcome_ui()

    def apply_theme_styles(self):
        """Applies colors globally to the root window base."""
        colors = THEMES[self.current_theme]
        self.root.configure(bg=colors["bg"])
        self.main_frame.configure(bg=colors["bg"])

    def toggle_theme(self):
        """Switches theme layout map and triggers an immediate screen redraw."""
        self.current_theme = "dark" if self.current_theme == "light" else "light"
        self.apply_theme_styles()
        
        # Redraw the exact page the user was looking at with new colors
        if self.current_view == "welcome":
            self.build_welcome_ui()
        elif self.current_view == "input":
            self.build_input_ui()
        elif self.current_view == "quiz":
            self.show_quiz()

    def create_theme_button(self, parent):
        """Helper to inject a matching theme switch pill on every screen view."""
        colors = THEMES[self.current_theme]
        theme_icon = "☀️ Light Mode" if self.current_theme == "dark" else "🌙 Dark Mode"
        
        btn = tk.Button(
            parent, text=theme_icon, font=("Arial", 9, "bold"),
            bg=colors["card_bg"], fg=colors["text"],
            activebackground=colors["primary"], activeforeground="white",
            bd=0, relief="flat", padx=10, pady=5, cursor="hand2",
            command=self.toggle_theme
        )
        return btn

    # ---------------- WELCOME SCREEN ---------------- #
    def build_welcome_ui(self):
        self.current_view = "welcome"
        self.clear_frame()
        colors = THEMES[self.current_theme]

        # Top Bar for Theme Switcher
        top_bar = tk.Frame(self.main_frame, bg=colors["bg"])
        top_bar.pack(fill="x", padx=20, pady=10)
        self.create_theme_button(top_bar).pack(side="right")

        # Core Welcome Panel Content
        content_box = tk.Frame(self.main_frame, bg=colors["bg"])
        content_box.pack(expand=True)

        tk.Label(content_box, text="Quiz Studio",
                 font=("Arial", 28, "bold"), bg=colors["bg"], fg=colors["primary"]).pack(pady=5)
        
        tk.Label(content_box, text="Create customized workflows or test your knowledge cleanly.",
                 font=("Arial", 11), bg=colors["bg"], fg=colors["text_muted"]).pack(pady=(0, 30))

        # Menu Selection Grid Configuration
        menu_frame = tk.Frame(content_box, bg=colors["bg"])
        menu_frame.pack()

        # Style configurations shared across primary UI actions
        btn_config = {
            "font": ("Arial", 11, "bold"), "fg": "white",
            "bd": 0, "relief": "flat", "width": 20, "pady": 12, "cursor": "hand2"
        }

        tk.Button(menu_frame, text="Manage Questions", bg=colors["secondary"],
                  command=self.build_input_ui, **btn_config).grid(row=0, column=0, padx=12)

        tk.Button(menu_frame, text="Start Quiz Elite", bg=colors["primary"],
                  command=self.start_quiz, **btn_config).grid(row=0, column=1, padx=12)


    # ---------------- INPUT FORM UI ---------------- #
    def build_input_ui(self):
        self.current_view = "input"
        self.clear_frame()
        colors = THEMES[self.current_theme]

        # Header utility track
        top_bar = tk.Frame(self.main_frame, bg=colors["bg"])
        top_bar.pack(fill="x", padx=20, pady=10)
        self.create_theme_button(top_bar).pack(side="right")

        tk.Label(self.main_frame, text="Add New Question",
                 font=("Arial", 18, "bold"), bg=colors["bg"], fg=colors["text"]).pack(pady=(0, 15))

        # Wrapper Sheet (Card Look)
        card = tk.Frame(self.main_frame, bg=colors["card_bg"], padx=20, pady=20)
        card.pack(fill="both", expand=True, padx=30, pady=(0, 10))

        # Main Question Input row
        tk.Label(card, text="Question text:", font=("Arial", 10, "bold"),
                 bg=colors["card_bg"], fg=colors["text"]).grid(row=0, column=0, sticky="w", pady=8)
        
        self.question_entry = tk.Entry(card, width=45, font=("Arial", 10), bd=0, bg=colors["entry_bg"], fg=colors["text"], insertbackground=colors["text"])
        self.question_entry.grid(row=0, column=1, columnspan=2, pady=8, ipady=4, padx=5)

        self.answer_entries = []
        self.correct_vars = []

        # Render 5 Custom Option slots dynamically matching modern inputs
        for i in range(5):
            tk.Label(card, text=f"Option {i+1}:", font=("Arial", 10),
                     bg=colors["card_bg"], fg=colors["text_muted"]).grid(row=i+1, column=0, sticky="w", pady=4)

            entry = tk.Entry(card, width=32, font=("Arial", 10), bd=0, bg=colors["entry_bg"], fg=colors["text"], insertbackground=colors["text"])
            entry.grid(row=i+1, column=1, pady=4, ipady=4, padx=5)

            var = tk.IntVar()
            chk = tk.Checkbutton(card, text="Correct Option", variable=var, font=("Arial", 9),
                                 bg=colors["card_bg"], fg=colors["text"], activebackground=colors["card_bg"], activeforeground=colors["primary"])
            chk.grid(row=i+1, column=2, padx=5)

            self.answer_entries.append(entry)
            self.correct_vars.append(var)

        # Operational Footer Toolbar Setup
        btn_frame = tk.Frame(self.main_frame, bg=colors["bg"])
        btn_frame.pack(pady=20)

        action_style = {"font": ("Arial", 10, "bold"), "fg": "white", "bd": 0, "relief": "flat", "width": 13, "pady": 8, "cursor": "hand2"}

        tk.Button(btn_frame, text="Save Data", bg=colors["success"], command=self.save_to_file, **action_style).grid(row=0, column=0, padx=6)
        tk.Button(btn_frame, text="Clear Canvas", bg=colors["danger"], command=self.clear_fields, **action_style).grid(row=0, column=1, padx=6)
        tk.Button(btn_frame, text="Main Menu", bg=colors["secondary"], command=self.build_welcome_ui, **action_style).grid(row=0, column=2, padx=6)


    def save_to_file(self):
        question = self.question_entry.get().strip()
        if not question:
            messagebox.showwarning("Validation Error", "The main question statement cannot be blank!")
            return

        answers = []
        correct_exists = False

        for i in range(5):
            text = self.answer_entries[i].get().strip()
            if text:
                is_correct = self.correct_vars[i].get()
                if is_correct:
                    correct_exists = True
                answers.append(f"{text}|{is_correct}")

        if not answers:
            messagebox.showwarning("Validation Error", "You must supply at least one structural option item.")
            return
        if not correct_exists:
            messagebox.showwarning("Validation Error", "Please flag at least one correct option using the checkboxes.")
            return

        with open(FILE_NAME, "a", encoding="utf-8") as f:
            f.write(question + ";" + ";".join(answers) + "\n")

        messagebox.showinfo("Saved", "Question cataloged successfully!")
        self.clear_fields()


    def clear_fields(self):
        self.question_entry.delete(0, tk.END)
        for e in self.answer_entries:
            e.delete(0, tk.END)
        for v in self.correct_vars:
            v.set(0)


    # ---------------- QUIZ ENVIRONMENT ---------------- #
    def start_quiz(self):
        try:
            with open(FILE_NAME, "r", encoding="utf-8") as f:
                lines = [line.strip() for line in f if line.strip()]
        except FileNotFoundError:
            messagebox.showerror("File Error", "No questions dataset discovered! Create some elements first.")
            return

        if not lines:
            messagebox.showwarning("Empty File", "The raw configuration text dataset holds no executable entries.")
            return

        self.questions = []
        for line in lines:
            parts = line.split(";")
            q_text = parts[0]
            answers = []

            for p in parts[1:]:
                if "|" in p:
                    text, correct = p.split("|")
                    answers.append((text, int(correct)))
            self.questions.append((q_text, answers))

        self.show_quiz()


    def show_quiz(self):
        self.current_view = "quiz"
        self.clear_frame()
        colors = THEMES[self.current_theme]

        top_bar = tk.Frame(self.main_frame, bg=colors["bg"])
        top_bar.pack(fill="x", padx=20, pady=10)
        self.create_theme_button(top_bar).pack(side="right")

        tk.Label(self.main_frame, text="Active Quiz Assessment",
                 font=("Arial", 18, "bold"), bg=colors["bg"], fg=colors["text"]).pack(pady=(0, 10))

        # Native Container Matrix for Scroll mechanics
        container = tk.Frame(self.main_frame, bg=colors["card_bg"], highlightthickness=1, highlightbackground=colors["entry_bg"])
        container.pack(fill="both", expand=True, padx=30, pady=5)

        canvas = tk.Canvas(container, bg=colors["card_bg"], highlightthickness=0)
        scroll = tk.Scrollbar(container, command=canvas.yview)
        quiz_frame = tk.Frame(canvas, bg=colors["card_bg"], padx=15)
        
        quiz_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=quiz_frame, anchor="nw")
        canvas.configure(yscrollcommand=scroll.set)

        scroll.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)

        self.vars = []

        # Dynamically loop and build question display components matching the selected theme color palette
        for i, (q, answers) in enumerate(self.questions):
            tk.Label(quiz_frame, text=f"Q{i+1}: {q}", font=("Arial", 11, "bold"),
                     bg=colors["card_bg"], fg=colors["primary"]).pack(anchor="w", pady=(15, 4))

            var = tk.IntVar(value=-1)
            self.vars.append(var)

            for idx, (text, _) in enumerate(answers):
                tk.Radiobutton(quiz_frame, text=text, variable=var, value=idx, font=("Arial", 10),
                               bg=colors["card_bg"], fg=colors["text"], 
                               activebackground=colors["card_bg"], activeforeground=colors["primary"]).pack(anchor="w", padx=15, pady=2)

        # Quiz Footer Actions Area Fixed
        btn_frame = tk.Frame(self.main_frame, bg=colors["bg"])
        btn_frame.pack(pady=20)

        action_style = {"font": ("Arial", 10, "bold"), "fg": "white", "bd": 0, "relief": "flat", "width": 15, "pady": 8, "cursor": "hand2"}

        tk.Button(btn_frame, text="Submit Sheet", bg=colors["success"], command=self.check_answers, **action_style).grid(row=0, column=0, padx=8)
        tk.Button(btn_frame, text="Abandon Quiz", bg=colors["secondary"], command=self.build_welcome_ui, **action_style).grid(row=0, column=1, padx=8)


    def check_answers(self):
        score = 0
        unanswered = 0

        for i, (q, answers) in enumerate(self.questions):
            selected = self.vars[i].get()
            if selected == -1:
                unanswered += 1
            elif answers[selected][1] == 1:
                score += 1

        if unanswered > 0:
            if not messagebox.askyesno("Incomplete submission", f"You have left {unanswered} item(s) unselected. Deliver answers anyway?"):
                return

        messagebox.showinfo("Final Metrics", f"Assessment concluded!\n\nYour Track Score: {score} out of {len(self.questions)}")
        self.build_welcome_ui()


    def clear_frame(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = QuestionApp(root)
    root.mainloop()