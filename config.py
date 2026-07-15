"""
Configuration module for the Online Quiz Platform.
Defines constants, theme colors, typography, and file paths.
"""

import os

# --- Window Configuration ---
WINDOW_TITLE = "Online Quiz Platform"
WINDOW_WIDTH = 900
WINDOW_HEIGHT = 650

# --- File Paths ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
QUESTIONS_FILE = os.path.join(BASE_DIR, "questions.json")
SCORES_FILE = os.path.join(BASE_DIR, "scores.json")

# --- UI Theme (Catppuccin Mocha Inspired Modern Dark Theme) ---
COLOR_BG = "#1e1e2e"          # Main dark background
COLOR_CARD = "#252538"        # Card background for questions/panels
COLOR_TEXT = "#cdd6f4"        # Main text color (light lavender/white)
COLOR_TEXT_MUTED = "#bac2de"  # Secondary/muted text color
COLOR_ACCENT = "#89b4fa"      # Accent primary color (soft ice blue)
COLOR_ACCENT_HOVER = "#b4befe" # Accent hover color
COLOR_CORRECT = "#a6e3a1"     # Correct option background / text (pastel green)
COLOR_WRONG = "#f38ba8"       # Wrong option background / text (pastel pink)
COLOR_NAV_BG = "#313244"      # Navigation button background

# --- Typography ---
FONT_FAMILY = "Segoe UI"
FONT_TITLE = (FONT_FAMILY, 24, "bold")
FONT_SUBTITLE = (FONT_FAMILY, 14, "normal")
FONT_HEADER = (FONT_FAMILY, 16, "bold")
FONT_BODY = (FONT_FAMILY, 12, "normal")
FONT_BUTTON = (FONT_FAMILY, 12, "bold")
FONT_SCORE = (FONT_FAMILY, 48, "bold")
