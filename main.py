"""
Main application file for the Online Quiz Platform.
Implements the Tkinter GUI logic, screen transitions, and interactive styling.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import config
import database
import quiz

class QuizApp:
    """
    Main Application Class for the Tkinter Quiz Platform GUI.
    """
    def __init__(self):
        self.root = tk.Tk()
        self.root.title(config.WINDOW_TITLE)
        self.root.geometry(f"{config.WINDOW_WIDTH}x{config.WINDOW_HEIGHT}")
        self.root.configure(bg=config.COLOR_BG)
        self.root.resizable(False, False)

        # Center window on screen
        self._center_window()

        # Quiz State
        self.session = None

        # UI Container Frame
        self.container = tk.Frame(self.root, bg=config.COLOR_BG)
        self.container.pack(fill="both", expand=True, padx=20, pady=20)

        # Initialize screen references
        self.current_screen = None

        # Style Configuration
        self._setup_styles()

        # Start on Welcome Screen
        self.show_welcome_screen()

    def _center_window(self) -> None:
        """Centers the Tkinter window on the monitor screen."""
        self.root.update_idletasks()
        width = config.WINDOW_WIDTH
        height = config.WINDOW_HEIGHT
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f"{width}x{height}+{x}+{y}")

    def _setup_styles(self) -> None:
        """Sets up ttk styles for clean modern widgets."""
        style = ttk.Style()
        style.theme_use("clam")
        
        # Configure TCombobox style to match dark theme
        style.configure(
            "TCombobox",
            fieldbackground=config.COLOR_CARD,
            background=config.COLOR_NAV_BG,
            foreground=config.COLOR_TEXT,
            bordercolor=config.COLOR_NAV_BG,
            arrowcolor=config.COLOR_ACCENT
        )
        style.map(
            "TCombobox",
            fieldbackground=[("readonly", config.COLOR_CARD)],
            foreground=[("readonly", config.COLOR_TEXT)]
        )

    def clear_screen(self) -> None:
        """Destroys current widgets in the container."""
        if self.current_screen:
            self.current_screen.destroy()

    def add_hover_effect(self, widget: tk.Widget, hover_bg: str, normal_bg: str) -> None:
        """Adds smooth background color changes on hover events."""
        widget.bind("<Enter>", lambda e: widget.config(bg=hover_bg))
        widget.bind("<Leave>", lambda e: widget.config(bg=normal_bg))

    # ==========================================
    # WELCOME SCREEN
    # ==========================================
    def show_welcome_screen(self) -> None:
        """Displays the main Welcome and Category Selection screen."""
        self.clear_screen()

        # Create screen frame
        self.current_screen = tk.Frame(self.container, bg=config.COLOR_BG)
        self.current_screen.pack(fill="both", expand=True)

        # Header Title
        title_label = tk.Label(
            self.current_screen,
            text="★ ONLINE QUIZ PORTAL ★",
            font=config.FONT_TITLE,
            fg=config.COLOR_ACCENT,
            bg=config.COLOR_BG
        )
        title_label.pack(pady=(20, 10))

        subtitle_label = tk.Label(
            self.current_screen,
            text="Challenge your knowledge across multiple categories!",
            font=config.FONT_SUBTITLE,
            fg=config.COLOR_TEXT_MUTED,
            bg=config.COLOR_BG
        )
        subtitle_label.pack(pady=(0, 30))

        # Main Layout: Two columns (Left: Selection Form, Right: Leaderboard)
        main_layout = tk.Frame(self.current_screen, bg=config.COLOR_BG)
        main_layout.pack(fill="both", expand=True)

        left_column = tk.Frame(main_layout, bg=config.COLOR_BG)
        left_column.pack(side="left", fill="both", expand=True, padx=(0, 20))

        right_column = tk.Frame(main_layout, bg=config.COLOR_BG)
        right_column.pack(side="right", fill="both", expand=True, padx=(20, 0))

        # --- LEFT COLUMN: Form & Category Selection ---
        form_card = tk.Frame(left_column, bg=config.COLOR_CARD, bd=0)
        form_card.pack(fill="both", expand=True, ipady=15)

        # Name Entry
        name_label = tk.Label(
            form_card,
            text="Enter Your Name:",
            font=config.FONT_HEADER,
            fg=config.COLOR_TEXT,
            bg=config.COLOR_CARD
        )
        name_label.pack(anchor="w", padx=25, pady=(25, 5))

        self.name_var = tk.StringVar(value="")
        name_entry = tk.Entry(
            form_card,
            textvariable=self.name_var,
            font=config.FONT_BODY,
            bg=config.COLOR_NAV_BG,
            fg=config.COLOR_TEXT,
            insertbackground=config.COLOR_TEXT,
            bd=0,
            highlightthickness=1,
            highlightcolor=config.COLOR_ACCENT,
            highlightbackground=config.COLOR_NAV_BG
        )
        name_entry.pack(fill="x", padx=25, ipady=8, pady=(0, 20))
        name_entry.focus()

        # Category Dropdown / List
        cat_label = tk.Label(
            form_card,
            text="Select Quiz Category:",
            font=config.FONT_HEADER,
            fg=config.COLOR_TEXT,
            bg=config.COLOR_CARD
        )
        cat_label.pack(anchor="w", padx=25, pady=(0, 5))

        # Dynamically load categories from json
        questions_db = database.load_questions()
        categories = list(questions_db.keys())
        
        # Graceful handling of empty categories
        if not categories:
            categories = ["General Knowledge", "Science", "Technology", "Sports"]

        self.category_var = tk.StringVar()
        category_dropdown = ttk.Combobox(
            form_card,
            textvariable=self.category_var,
            values=categories,
            font=config.FONT_BODY,
            state="readonly"
        )
        category_dropdown.pack(fill="x", padx=25, ipady=5, pady=(0, 30))
        if categories:
            category_dropdown.current(0)

        # Start Quiz Button
        start_btn = tk.Button(
            form_card,
            text="START QUIZ",
            font=config.FONT_BUTTON,
            bg=config.COLOR_ACCENT,
            fg=config.COLOR_BG,
            activebackground=config.COLOR_ACCENT_HOVER,
            activeforeground=config.COLOR_BG,
            bd=0,
            cursor="hand2",
            command=self.start_quiz
        )
        start_btn.pack(fill="x", padx=25, ipady=12)
        self.add_hover_effect(start_btn, config.COLOR_ACCENT_HOVER, config.COLOR_ACCENT)

        # --- RIGHT COLUMN: High Scores Dashboard ---
        leaderboard_card = tk.Frame(right_column, bg=config.COLOR_CARD, bd=0)
        leaderboard_card.pack(fill="both", expand=True)

        leaderboard_title = tk.Label(
            leaderboard_card,
            text="🏆 RECENT LEADERBOARD",
            font=config.FONT_HEADER,
            fg=config.COLOR_ACCENT,
            bg=config.COLOR_CARD
        )
        leaderboard_title.pack(anchor="w", padx=20, pady=(20, 10))

        # Scores Canvas / Scrollable list
        scores_frame = tk.Frame(leaderboard_card, bg=config.COLOR_CARD)
        scores_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        scores = database.load_scores()
        # Sort scores by percentage descending with type safety
        def safe_sort_key(x):
            try:
                return float(x.get("percentage", 0))
            except (TypeError, ValueError):
                return 0.0

        sorted_scores = sorted(scores, key=safe_sort_key, reverse=True)[:6]

        if not sorted_scores:
            empty_lbl = tk.Label(
                scores_frame,
                text="No scores recorded yet. Be the first!",
                font=config.FONT_BODY,
                fg=config.COLOR_TEXT_MUTED,
                bg=config.COLOR_CARD
            )
            empty_lbl.pack(pady=40)
        else:
            # Create a headers row
            hdr_frame = tk.Frame(scores_frame, bg=config.COLOR_CARD)
            hdr_frame.pack(fill="x", pady=(0, 5))
            
            tk.Label(hdr_frame, text="Player", font=config.FONT_BODY, fg=config.COLOR_TEXT_MUTED, bg=config.COLOR_CARD, width=12, anchor="w").pack(side="left")
            tk.Label(hdr_frame, text="Category", font=config.FONT_BODY, fg=config.COLOR_TEXT_MUTED, bg=config.COLOR_CARD, width=12, anchor="w").pack(side="left")
            tk.Label(hdr_frame, text="Score", font=config.FONT_BODY, fg=config.COLOR_TEXT_MUTED, bg=config.COLOR_CARD, width=8, anchor="e").pack(side="right")

            separator = tk.Frame(scores_frame, bg=config.COLOR_NAV_BG, height=1)
            separator.pack(fill="x", pady=(0, 10))

            for item in sorted_scores:
                row = tk.Frame(scores_frame, bg=config.COLOR_CARD)
                row.pack(fill="x", pady=4)
                
                # Truncate long player names
                p_name = item.get("player_name", "Unknown")
                if len(p_name) > 12:
                    p_name = p_name[:10] + ".."
                    
                tk.Label(row, text=p_name, font=config.FONT_BODY, fg=config.COLOR_TEXT, bg=config.COLOR_CARD, width=12, anchor="w").pack(side="left")
                
                cat = item.get("category", "General")
                if len(cat) > 12:
                    cat = cat[:10] + ".."
                tk.Label(row, text=cat, font=config.FONT_BODY, fg=config.COLOR_TEXT_MUTED, bg=config.COLOR_CARD, width=12, anchor="w").pack(side="left")
                
                pct = f"{item.get('percentage', 0)}%"
                tk.Label(row, text=pct, font=config.FONT_BODY, fg=config.COLOR_CORRECT, bg=config.COLOR_CARD, width=8, anchor="e").pack(side="right")

    def start_quiz(self) -> None:
        """Validates inputs and transitions to the Quiz session."""
        name = self.name_var.get().strip()
        category = self.category_var.get()

        if not name:
            messagebox.showwarning("Name Required", "Please enter your name to start the quiz!")
            return

        # Load questions to verify if category contains questions
        questions_db = database.load_questions()
        if category not in questions_db or not questions_db[category]:
            messagebox.showerror(
                "Error Loading Questions",
                f"No questions found for category '{category}' in questions.json!\n"
                "Please configure questions.json first."
            )
            return

        # Initialize the session
        self.session = quiz.QuizSession(player_name=name, category=category)
        self.show_quiz_screen()

    # ==========================================
    # QUIZ PLAY SCREEN
    # ==========================================
    def show_quiz_screen(self) -> None:
        """Displays the interactive quiz card and navigation controls."""
        self.clear_screen()

        self.current_screen = tk.Frame(self.container, bg=config.COLOR_BG)
        self.current_screen.pack(fill="both", expand=True)

        # Header Info: Category and answered ratio
        header_panel = tk.Frame(self.current_screen, bg=config.COLOR_BG)
        header_panel.pack(fill="x", pady=(10, 15))

        self.category_lbl = tk.Label(
            header_panel,
            text=f"Category: {self.session.category}",
            font=config.FONT_SUBTITLE,
            fg=config.COLOR_ACCENT,
            bg=config.COLOR_BG
        )
        self.category_lbl.pack(side="left")

        self.progress_lbl = tk.Label(
            header_panel,
            text="",
            font=config.FONT_SUBTITLE,
            fg=config.COLOR_TEXT_MUTED,
            bg=config.COLOR_BG
        )
        self.progress_lbl.pack(side="right")

        # Custom Canvas Progress Bar
        self.progress_canvas = tk.Canvas(
            self.current_screen,
            height=8,
            bg=config.COLOR_NAV_BG,
            bd=0,
            highlightthickness=0
        )
        self.progress_canvas.pack(fill="x", pady=(0, 20))

        # Main Question Card Frame
        self.question_card = tk.Frame(self.current_screen, bg=config.COLOR_CARD, bd=0)
        self.question_card.pack(fill="both", expand=True, ipady=10)

        # Question Label
        self.question_text = tk.Label(
            self.question_card,
            text="",
            font=config.FONT_HEADER,
            fg=config.COLOR_TEXT,
            bg=config.COLOR_CARD,
            wraplength=800,
            justify="center"
        )
        self.question_text.pack(fill="x", padx=40, pady=(35, 25))

        # Options Container Frame
        self.options_frame = tk.Frame(self.question_card, bg=config.COLOR_CARD)
        self.options_frame.pack(fill="x", padx=50)

        # We will hold reference to option widgets
        self.option_buttons = []
        
        # Instantiate 4 custom Option Selection cards
        for i in range(4):
            btn = tk.Button(
                self.options_frame,
                text="",
                font=config.FONT_BODY,
                bg=config.COLOR_NAV_BG,
                fg=config.COLOR_TEXT,
                activebackground=config.COLOR_ACCENT,
                activeforeground=config.COLOR_BG,
                bd=0,
                anchor="w",
                padx=20,
                cursor="hand2",
                command=lambda idx=i: self.select_option(idx)
            )
            btn.pack(fill="x", pady=8, ipady=12)
            self.option_buttons.append(btn)

        # Footer Navigation Panel
        nav_panel = tk.Frame(self.current_screen, bg=config.COLOR_BG)
        nav_panel.pack(fill="x", pady=(20, 10))

        self.prev_btn = tk.Button(
            nav_panel,
            text="◀ Previous",
            font=config.FONT_BUTTON,
            bg=config.COLOR_NAV_BG,
            fg=config.COLOR_TEXT,
            activebackground=config.COLOR_ACCENT,
            activeforeground=config.COLOR_BG,
            bd=0,
            padx=15,
            pady=10,
            cursor="hand2",
            command=self.prev_question
        )
        self.prev_btn.pack(side="left")
        self.add_hover_effect(self.prev_btn, config.COLOR_NAV_BG, config.COLOR_NAV_BG) # fallback hover binding updated dynamically

        self.next_btn = tk.Button(
            nav_panel,
            text="Next ▶",
            font=config.FONT_BUTTON,
            bg=config.COLOR_ACCENT,
            fg=config.COLOR_BG,
            activebackground=config.COLOR_ACCENT_HOVER,
            activeforeground=config.COLOR_BG,
            bd=0,
            padx=15,
            pady=10,
            cursor="hand2",
            command=self.next_question
        )
        self.next_btn.pack(side="right")
        self.add_hover_effect(self.next_btn, config.COLOR_ACCENT_HOVER, config.COLOR_ACCENT)

        self.submit_btn = tk.Button(
            nav_panel,
            text="Submit Quiz 🗲",
            font=config.FONT_BUTTON,
            bg=config.COLOR_CORRECT,
            fg=config.COLOR_BG,
            activebackground="#8ef588",
            activeforeground=config.COLOR_BG,
            bd=0,
            padx=20,
            pady=10,
            cursor="hand2",
            command=self.confirm_submission
        )
        # Positioned right next to "Next" if not the last question, or replaces it.
        # We will pack/unpack it dynamically in update_question_display

        # Load initial display
        self.update_question_display()

    def update_question_display(self) -> None:
        """Refreshes the question content, highlights, progress indicators and nav states."""
        current_question = self.session.get_current_question()
        if not current_question:
            return

        # 1. Update Question & Option Text
        self.question_text.config(text=f"Q{self.session.current_index + 1}. {current_question.text}")
        
        selected_index = self.session.get_selected_answer_index()

        for idx, btn in enumerate(self.option_buttons):
            if idx < len(current_question.options):
                btn.config(
                    text=f" {chr(65+idx)}.   {current_question.options[idx]}",
                    state="normal"
                )
                btn.pack(fill="x", pady=8, ipady=12)
                
                # Highlight selected option
                if selected_index == idx:
                    btn.config(bg=config.COLOR_ACCENT, fg=config.COLOR_BG)
                    self.add_hover_effect(btn, config.COLOR_ACCENT, config.COLOR_ACCENT)
                else:
                    btn.config(bg=config.COLOR_NAV_BG, fg=config.COLOR_TEXT)
                    self.add_hover_effect(btn, config.COLOR_NAV_BG, config.COLOR_NAV_BG) # Let's add hover back
                    # Custom hover for unselected
                    btn.bind("<Enter>", lambda e, b=btn: b.config(bg="#3b3d54") if self.session.get_selected_answer_index() != self.option_buttons.index(b) else None)
                    btn.bind("<Leave>", lambda e, b=btn: b.config(bg=config.COLOR_NAV_BG) if self.session.get_selected_answer_index() != self.option_buttons.index(b) else None)
            else:
                btn.pack_forget()

        # 2. Update Progress Info
        current_num = self.session.current_index + 1
        total_num = self.session.total_questions
        self.progress_lbl.config(text=f"Question {current_num} of {total_num}")

        # Update Progress Bar Canvas
        self.progress_canvas.delete("all")
        self.root.update_idletasks()
        w = self.progress_canvas.winfo_width()
        pct = current_num / total_num
        self.progress_canvas.create_rectangle(0, 0, w * pct, 8, fill=config.COLOR_ACCENT, width=0)

        # 3. Update Nav Button States
        # Previous Button
        if self.session.is_first():
            self.prev_btn.config(state="disabled", bg="#28293d", fg="#60617a")
            self.prev_btn.unbind("<Enter>")
            self.prev_btn.unbind("<Leave>")
        else:
            self.prev_btn.config(state="normal", bg=config.COLOR_NAV_BG, fg=config.COLOR_TEXT)
            self.add_hover_effect(self.prev_btn, "#3b3d54", config.COLOR_NAV_BG)

        # Next & Submit Button visibility
        if self.session.is_last():
            # Replaced Next with Submit or just pack Submit prominent
            self.next_btn.pack_forget()
            self.submit_btn.pack(side="right")
        else:
            self.submit_btn.pack_forget()
            self.next_btn.pack(side="right")

    def select_option(self, option_index: int) -> None:
        """Selects an option for the current question."""
        self.session.select_answer(option_index)
        self.update_question_display()

    def next_question(self) -> None:
        """Navigates to the next question."""
        self.session.next_question()
        self.update_question_display()

    def prev_question(self) -> None:
        """Navigates to the previous question."""
        self.session.prev_question()
        self.update_question_display()

    def confirm_submission(self) -> None:
        """Prompts warning if unanswered, then submits quiz."""
        answered = self.session.get_answered_count()
        total = self.session.total_questions

        if answered < total:
            remaining = total - answered
            confirm = messagebox.askyesno(
                "Incomplete Quiz",
                f"You have left {remaining} questions unanswered.\n"
                "Are you sure you want to submit anyway?"
            )
            if not confirm:
                return
        else:
            confirm = messagebox.askyesno("Submit Quiz", "Are you sure you want to submit your quiz?")
            if not confirm:
                return

        # Perform submission
        results = self.session.submit_quiz()
        self.show_result_screen(results)

    # ==========================================
    # RESULT SCREEN
    # ==========================================
    def show_result_screen(self, results: dict) -> None:
        """Displays the score card, metrics visualizer and action options."""
        self.clear_screen()

        self.current_screen = tk.Frame(self.container, bg=config.COLOR_BG)
        self.current_screen.pack(fill="both", expand=True)

        # Header Title
        title_label = tk.Label(
            self.current_screen,
            text="🏆 QUIZ COMPLETED 🏆",
            font=config.FONT_TITLE,
            fg=config.COLOR_ACCENT,
            bg=config.COLOR_BG
        )
        title_label.pack(pady=(20, 5))

        subtitle_label = tk.Label(
            self.current_screen,
            text=f"Well done, {results['player_name']}! Here is your performance overview:",
            font=config.FONT_SUBTITLE,
            fg=config.COLOR_TEXT_MUTED,
            bg=config.COLOR_BG
        )
        subtitle_label.pack(pady=(0, 20))

        # Main Score Board Panel (Two columns: visual gauge left, numbers right)
        scoreboard_card = tk.Frame(self.current_screen, bg=config.COLOR_CARD, bd=0)
        scoreboard_card.pack(fill="both", expand=True, padx=40, pady=10)

        left_panel = tk.Frame(scoreboard_card, bg=config.COLOR_CARD)
        left_panel.pack(side="left", fill="both", expand=True, padx=20, pady=20)

        right_panel = tk.Frame(scoreboard_card, bg=config.COLOR_CARD)
        right_panel.pack(side="right", fill="both", expand=True, padx=20, pady=20)

        # --- LEFT PANEL: Drawing a Radial/Circle Gauge ---
        gauge_canvas = tk.Canvas(
            left_panel,
            width=200,
            height=200,
            bg=config.COLOR_CARD,
            bd=0,
            highlightthickness=0
        )
        gauge_canvas.pack(pady=10)

        percentage = results["percentage"]
        correct_color = config.COLOR_CORRECT if percentage >= 50 else config.COLOR_WRONG

        # Draw circle progress indicator
        # Background arc
        gauge_canvas.create_arc(20, 20, 180, 180, start=0, extent=359.99, outline="#313244", width=15, style="arc")
        # Filled active progress arc (clockwise direction: start=90, extend values negative for clockwise)
        # Cap at -359.99 to prevent arc collapse/overlap issues in some Tkinter/Tcl backend versions
        extent = -(percentage / 100.0) * 359.99
        gauge_canvas.create_arc(20, 20, 180, 180, start=90, extent=extent, outline=correct_color, width=15, style="arc")
        
        # Percentage text
        gauge_canvas.create_text(
            100, 100,
            text=f"{round(percentage)}%",
            font=config.FONT_SCORE,
            fill=config.COLOR_TEXT
        )

        # --- RIGHT PANEL: Stats Table ---
        stat_rows = [
            ("Category Selected:", results["category"], config.COLOR_TEXT),
            ("Total Questions:", str(results["total"]), config.COLOR_TEXT),
            ("Correct Answers:", str(results["correct"]), config.COLOR_CORRECT),
            ("Wrong Answers:", str(results["wrong"]), config.COLOR_WRONG),
        ]

        for label_text, value_text, color in stat_rows:
            row_frame = tk.Frame(right_panel, bg=config.COLOR_CARD)
            row_frame.pack(fill="x", pady=10)
            
            lbl = tk.Label(row_frame, text=label_text, font=config.FONT_HEADER, fg=config.COLOR_TEXT_MUTED, bg=config.COLOR_CARD, anchor="w")
            lbl.pack(side="left")
            
            val = tk.Label(row_frame, text=value_text, font=config.FONT_HEADER, fg=color, bg=config.COLOR_CARD, anchor="e")
            val.pack(side="right")

        # Action Buttons Panel at bottom of result screen
        btn_panel = tk.Frame(self.current_screen, bg=config.COLOR_BG)
        btn_panel.pack(fill="x", pady=25)

        restart_btn = tk.Button(
            btn_panel,
            text="🔄 Restart Quiz",
            font=config.FONT_BUTTON,
            bg=config.COLOR_ACCENT,
            fg=config.COLOR_BG,
            activebackground=config.COLOR_ACCENT_HOVER,
            activeforeground=config.COLOR_BG,
            bd=0,
            padx=20,
            pady=12,
            cursor="hand2",
            command=self.show_welcome_screen
        )
        restart_btn.pack(side="left", padx=(100, 10))
        self.add_hover_effect(restart_btn, config.COLOR_ACCENT_HOVER, config.COLOR_ACCENT)

        exit_btn = tk.Button(
            btn_panel,
            text="🚪 Exit Application",
            font=config.FONT_BUTTON,
            bg=config.COLOR_NAV_BG,
            fg=config.COLOR_TEXT,
            activebackground=config.COLOR_WRONG,
            activeforeground=config.COLOR_BG,
            bd=0,
            padx=20,
            pady=12,
            cursor="hand2",
            command=self.root.quit
        )
        exit_btn.pack(side="right", padx=(10, 100))
        self.add_hover_effect(exit_btn, config.COLOR_WRONG, config.COLOR_NAV_BG)


if __name__ == "__main__":
    app = QuizApp()
    app.root.mainloop()
