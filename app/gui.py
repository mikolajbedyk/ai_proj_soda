"""Domain-agnostic Tkinter GUI driven strictly by CLIPS facts and JSON resources."""

import json
from pathlib import Path
import tkinter as tk
from tkinter import ttk, messagebox
from typing import Any, Dict, List

from app.engine import ExpertSystemEngine, QuestionState, Recommendation


class ExpertSystemGUI:
    """Presentation layer: renders questions and conclusions using external resources."""

    # Visual theme palette (warm soda-pop aesthetic)
    BG_MAIN = "#1F1A17"
    BG_CARD = "#2B2420"
    BG_CARD_ALT = "#352C27"
    ACCENT = "#E85D2A"
    ACCENT_HOVER = "#FF7442"
    ACCENT_GREEN = "#4CAF50"
    TEXT_PRIMARY = "#F8F4F0"
    TEXT_MUTED = "#B8ABA2"
    BORDER = "#463B35"

    def __init__(
        self,
        root: tk.Tk,
        engine: ExpertSystemEngine,
        resources_path: Path,
        default_lang: str = "pl",
    ) -> None:
        self.root = root
        self.engine = engine
        with open(resources_path, "r", encoding="utf-8") as fh:
            self.resources: Dict[str, Any] = json.load(fh)

        self.lang = default_lang if default_lang in self.resources["ui"] else "en"
        self._single_var = tk.StringVar(value="")
        self._multi_vars: Dict[str, tk.BooleanVar] = {}
        self._current_question: QuestionState | None = None

        self._configure_window()
        self._build_layout()
        self._render_state()

    def _t_ui(self, key: str, **kwargs: Any) -> str:
        text = self.resources["ui"][self.lang].get(key, key)
        return text.format(**kwargs) if kwargs else text

    def _t_option(self, symbol: str) -> str:
        entry = self.resources.get("options", {}).get(symbol, {})
        return entry.get(self.lang, symbol)

    def _t_question(self, attr: str) -> str:
        entry = self.resources.get("questions", {}).get(attr, {})
        return entry.get(self.lang, attr)

    def _t_category(self, cat: str) -> str:
        entry = self.resources.get("categories", {}).get(cat, {})
        return entry.get(self.lang, cat)

    def _t_drink(self, drink_id: str) -> Dict[str, str]:
        entry = self.resources.get("drinks", {}).get(drink_id, {})
        return {
            "name": entry.get("name", drink_id),
            "description": entry.get(self.lang, ""),
        }

    def _configure_window(self) -> None:
        self.root.title(self._t_ui("window_title"))
        self.root.geometry("760x620")
        self.root.minsize(640, 520)
        self.root.configure(bg=self.BG_MAIN)

        style = ttk.Style(self.root)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        style.configure(
            "Vertical.TScrollbar",
            background=self.BG_CARD_ALT,
            troughcolor=self.BG_MAIN,
            bordercolor=self.BG_MAIN,
            arrowcolor=self.TEXT_MUTED,
        )

        self.root.bind("<Return>", lambda _e: self._on_next_if_active())

    def _build_layout(self) -> None:
        # Top header bar
        header = tk.Frame(self.root, bg=self.BG_CARD, padx=24, pady=16)
        header.pack(fill=tk.X)

        title_block = tk.Frame(header, bg=self.BG_CARD)
        title_block.pack(side=tk.LEFT, fill=tk.X, expand=True)

        self.lbl_header_title = tk.Label(
            title_block,
            text="",
            font=("Segoe UI", 18, "bold"),
            fg=self.TEXT_PRIMARY,
            bg=self.BG_CARD,
            anchor="w",
        )
        self.lbl_header_title.pack(fill=tk.X)

        self.lbl_header_subtitle = tk.Label(
            title_block,
            text="",
            font=("Segoe UI", 10),
            fg=self.TEXT_MUTED,
            bg=self.BG_CARD,
            anchor="w",
        )
        self.lbl_header_subtitle.pack(fill=tk.X, pady=(2, 0))

        # Language switcher
        lang_frame = tk.Frame(header, bg=self.BG_CARD)
        lang_frame.pack(side=tk.RIGHT, anchor="n")

        self.lbl_lang = tk.Label(
            lang_frame,
            text="",
            font=("Segoe UI", 9),
            fg=self.TEXT_MUTED,
            bg=self.BG_CARD,
        )
        self.lbl_lang.pack(side=tk.LEFT, padx=(0, 8))

        self.lang_buttons: Dict[str, tk.Button] = {}
        for code in self.resources["ui"].keys():
            btn = tk.Button(
                lang_frame,
                text=code.upper(),
                font=("Segoe UI", 9, "bold"),
                width=4,
                bd=0,
                cursor="hand2",
                command=lambda c=code: self._set_language(c),
            )
            btn.pack(side=tk.LEFT, padx=2)
            self.lang_buttons[code] = btn

        # Accent divider
        tk.Frame(self.root, bg=self.ACCENT, height=3).pack(fill=tk.X)

        # Main content container
        self.content_frame = tk.Frame(self.root, bg=self.BG_MAIN, padx=24, pady=20)
        self.content_frame.pack(fill=tk.BOTH, expand=True)

        # Navigation bar
        nav_bar = tk.Frame(self.root, bg=self.BG_CARD, padx=24, pady=12)
        nav_bar.pack(fill=tk.X, side=tk.BOTTOM)

        self.btn_back = tk.Button(
            nav_bar,
            text="",
            font=("Segoe UI", 10, "bold"),
            bg=self.BG_CARD_ALT,
            fg=self.TEXT_PRIMARY,
            activebackground=self.BORDER,
            activeforeground=self.TEXT_PRIMARY,
            bd=0,
            padx=16,
            pady=8,
            cursor="hand2",
            command=self._on_back,
        )
        self.btn_back.pack(side=tk.LEFT)

        self.btn_restart = tk.Button(
            nav_bar,
            text="",
            font=("Segoe UI", 10),
            bg=self.BG_CARD_ALT,
            fg=self.TEXT_MUTED,
            activebackground=self.BORDER,
            activeforeground=self.TEXT_PRIMARY,
            bd=0,
            padx=14,
            pady=8,
            cursor="hand2",
            command=self._on_restart,
        )
        self.btn_restart.pack(side=tk.LEFT, padx=(10, 0))

        self.btn_next = tk.Button(
            nav_bar,
            text="",
            font=("Segoe UI", 10, "bold"),
            bg=self.ACCENT,
            fg=self.TEXT_PRIMARY,
            activebackground=self.ACCENT_HOVER,
            activeforeground=self.TEXT_PRIMARY,
            bd=0,
            padx=22,
            pady=8,
            cursor="hand2",
            command=self._on_next,
        )
        self.btn_next.pack(side=tk.RIGHT)

        # Footer
        self.lbl_footer = tk.Label(
            self.root,
            text="",
            font=("Segoe UI", 8),
            fg=self.TEXT_MUTED,
            bg=self.BG_MAIN,
            pady=4,
        )
        self.lbl_footer.pack(fill=tk.X, side=tk.BOTTOM)

    def _set_language(self, lang_code: str) -> None:
        if lang_code != self.lang:
            self.lang = lang_code
            self._render_state()

    def _update_static_chrome(self) -> None:
        self.root.title(self._t_ui("window_title"))
        self.lbl_header_title.config(text=self._t_ui("header_title"))
        self.lbl_header_subtitle.config(text=self._t_ui("header_subtitle"))
        self.lbl_lang.config(text=self._t_ui("language_label"))
        self.btn_back.config(text=self._t_ui("btn_back"))
        self.btn_restart.config(text=self._t_ui("btn_restart"))
        self.btn_next.config(text=self._t_ui("btn_next"))
        self.lbl_footer.config(text=self._t_ui("footer_info"))

        for code, btn in self.lang_buttons.items():
            if code == self.lang:
                btn.config(bg=self.ACCENT, fg=self.TEXT_PRIMARY)
            else:
                btn.config(bg=self.BG_CARD_ALT, fg=self.TEXT_MUTED)

    def _clear_content(self) -> None:
        for widget in self.content_frame.winfo_children():
            widget.destroy()

    def _render_state(self) -> None:
        self._update_static_chrome()
        self._clear_content()

        has_history = len(self.engine.get_history()) > 0
        self.btn_back.config(state=tk.NORMAL if has_history else tk.DISABLED)

        recommendations = self.engine.get_recommendations()
        question = self.engine.get_current_question()
        self._current_question = question

        if recommendations:
            self.btn_next.pack_forget()
            self._render_recommendations(recommendations)
        elif question is not None:
            if not self.btn_next.winfo_ismapped():
                self.btn_next.pack(side=tk.RIGHT)
            self._render_question(question)

    def _render_question(self, question: QuestionState) -> None:
        step = len(self.engine.get_history()) + 1

        card = tk.Frame(
            self.content_frame,
            bg=self.BG_CARD,
            padx=28,
            pady=24,
            highlightbackground=self.BORDER,
            highlightthickness=1,
        )
        card.pack(fill=tk.BOTH, expand=True)

        tk.Label(
            card,
            text=self._t_ui("question_progress", step=step),
            font=("Segoe UI", 10, "bold"),
            fg=self.ACCENT,
            bg=self.BG_CARD,
            anchor="w",
        ).pack(fill=tk.X)

        tk.Label(
            card,
            text=self._t_question(question.attribute),
            font=("Segoe UI", 16, "bold"),
            fg=self.TEXT_PRIMARY,
            bg=self.BG_CARD,
            wraplength=640,
            justify=tk.LEFT,
            anchor="w",
        ).pack(fill=tk.X, pady=(10, 20))

        tk.Label(
            card,
            text=self._t_ui("select_prompt"),
            font=("Segoe UI", 10),
            fg=self.TEXT_MUTED,
            bg=self.BG_CARD,
            anchor="w",
        ).pack(fill=tk.X, pady=(0, 10))

        options_frame = tk.Frame(card, bg=self.BG_CARD)
        options_frame.pack(fill=tk.X, anchor="w")

        self._single_var.set("")
        self._multi_vars.clear()

        if question.selection_mode == "multiple":
            for val in question.allowed_values:
                var = tk.BooleanVar(value=False)
                self._multi_vars[val] = var
                cb = tk.Checkbutton(
                    options_frame,
                    text=self._t_option(val),
                    variable=var,
                    font=("Segoe UI", 13),
                    fg=self.TEXT_PRIMARY,
                    bg=self.BG_CARD_ALT,
                    activebackground=self.BORDER,
                    activeforeground=self.TEXT_PRIMARY,
                    selectcolor=self.BG_MAIN,
                    indicatoron=True,
                    anchor="w",
                    padx=16,
                    pady=10,
                    cursor="hand2",
                )
                cb.pack(fill=tk.X, pady=5)
        else:
            for val in question.allowed_values:
                rb = tk.Radiobutton(
                    options_frame,
                    text=self._t_option(val),
                    variable=self._single_var,
                    value=val,
                    font=("Segoe UI", 13),
                    fg=self.TEXT_PRIMARY,
                    bg=self.BG_CARD_ALT,
                    activebackground=self.BORDER,
                    activeforeground=self.TEXT_PRIMARY,
                    selectcolor=self.BG_MAIN,
                    anchor="w",
                    padx=16,
                    pady=10,
                    cursor="hand2",
                )
                rb.pack(fill=tk.X, pady=5)

    def _render_recommendations(self, recommendations: List[Recommendation]) -> None:
        # Scrollable container for results + reasoning history
        canvas = tk.Canvas(
            self.content_frame,
            bg=self.BG_MAIN,
            highlightthickness=0,
        )
        scrollbar = ttk.Scrollbar(
            self.content_frame, orient="vertical", command=canvas.yview
        )
        inner = tk.Frame(canvas, bg=self.BG_MAIN)

        inner.bind(
            "<Configure>",
            lambda _e: canvas.configure(scrollregion=canvas.bbox("all")),
        )
        window_id = canvas.create_window((0, 0), window=inner, anchor="nw")
        canvas.bind(
            "<Configure>",
            lambda e: canvas.itemconfig(window_id, width=e.width),
        )
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Result header card
        header_card = tk.Frame(
            inner,
            bg=self.BG_CARD,
            padx=20,
            pady=16,
            highlightbackground=self.ACCENT_GREEN,
            highlightthickness=2,
        )
        header_card.pack(fill=tk.X, pady=(0, 14))

        tk.Label(
            header_card,
            text=self._t_ui("result_title"),
            font=("Segoe UI", 16, "bold"),
            fg=self.ACCENT_GREEN,
            bg=self.BG_CARD,
            anchor="w",
        ).pack(fill=tk.X)

        category_name = self._t_category(recommendations[0].category)
        tk.Label(
            header_card,
            text=f"{self._t_ui('category_label')} {category_name}",
            font=("Segoe UI", 11, "bold"),
            fg=self.TEXT_PRIMARY,
            bg=self.BG_CARD,
            anchor="w",
        ).pack(fill=tk.X, pady=(4, 2))

        tk.Label(
            header_card,
            text=self._t_ui("result_subtitle"),
            font=("Segoe UI", 10),
            fg=self.TEXT_MUTED,
            bg=self.BG_CARD,
            anchor="w",
        ).pack(fill=tk.X)

        # Recommended drink cards
        for rec in recommendations:
            info = self._t_drink(rec.drink)
            drink_card = tk.Frame(
                inner,
                bg=self.BG_CARD_ALT,
                padx=18,
                pady=12,
                highlightbackground=self.BORDER,
                highlightthickness=1,
            )
            drink_card.pack(fill=tk.X, pady=4)

            tk.Label(
                drink_card,
                text=f"🥤  {info['name']}",
                font=("Segoe UI", 13, "bold"),
                fg=self.TEXT_PRIMARY,
                bg=self.BG_CARD_ALT,
                anchor="w",
            ).pack(fill=tk.X)

            if info["description"]:
                tk.Label(
                    drink_card,
                    text=info["description"],
                    font=("Segoe UI", 10),
                    fg=self.TEXT_MUTED,
                    bg=self.BG_CARD_ALT,
                    wraplength=620,
                    justify=tk.LEFT,
                    anchor="w",
                ).pack(fill=tk.X, pady=(3, 0))

        # Reasoning / Answer history box
        history = self.engine.get_history()
        if history:
            hist_card = tk.Frame(
                inner,
                bg=self.BG_CARD,
                padx=18,
                pady=12,
                highlightbackground=self.BORDER,
                highlightthickness=1,
            )
            hist_card.pack(fill=tk.X, pady=(14, 4))

            tk.Label(
                hist_card,
                text=self._t_ui("history_title"),
                font=("Segoe UI", 10, "bold"),
                fg=self.ACCENT,
                bg=self.BG_CARD,
                anchor="w",
            ).pack(fill=tk.X, pady=(0, 6))

            for idx, (attr, vals) in enumerate(history, start=1):
                ans_text = ", ".join(self._t_option(v) for v in vals)
                tk.Label(
                    hist_card,
                    text=f"{idx}. {self._t_question(attr)}  →  {ans_text}",
                    font=("Segoe UI", 9),
                    fg=self.TEXT_MUTED,
                    bg=self.BG_CARD,
                    wraplength=620,
                    justify=tk.LEFT,
                    anchor="w",
                ).pack(fill=tk.X, pady=1)

    def _on_next_if_active(self) -> None:
        if self._current_question is not None:
            self._on_next()

    def _on_next(self) -> None:
        if self._current_question is None:
            return

        if self._current_question.selection_mode == "multiple":
            selected = [val for val, var in self._multi_vars.items() if var.get()]
        else:
            val = self._single_var.get()
            selected = [val] if val else []

        if not selected:
            messagebox.showwarning(
                self._t_ui("window_title"),
                self._t_ui("no_selection_warning"),
            )
            return

        self.engine.submit_answer(self._current_question.attribute, selected)
        self._render_state()

    def _on_back(self) -> None:
        if self.engine.go_back():
            self._render_state()

    def _on_restart(self) -> None:
        self.engine.reset()
        self._render_state()
