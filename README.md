# Online Quiz Platform

A complete, modern, and user-friendly Python-based desktop application for taking quizzes across various categories. Built using a sleek Dark Theme and native standard Python libraries.

## Project Overview

The **Online Quiz Platform** allows users to challenge themselves with multiple-choice questions across different categories like General Knowledge, Science, Technology, and Sports. Features include full backward/forward question navigation, progress visualizers, leaderboard score tracking, and an interactive dynamic result canvas.

---

## Features

1. **Modern Dark Theme GUI:** Clean visual appearance using the Catppuccin Mocha color palette, featuring flat styled widgets, custom fonts, hover micro-animations, and centered windows.
2. **Category Selection:** Instantly load different quiz decks from a dynamically parsed JSON configuration.
3. **Dynamic Navigation Deck:**
   - Previous and Next buttons to review and modify choices.
   - Live visual progress bar reflecting the current status.
   - Dynamic validation warnings before submission to prevent accidentally leaving blank answers.
4. **Visual Results Dashboard:**
   - Score gauge drawn dynamically on a Canvas element showing the percentage.
   - Stat breakdown including Total Questions, Correct Answers, Wrong Answers, and Percentage Score.
5. **Leaderboard Tracking:**
   - Top scores are stored and loaded from `scores.json`.
   - Real-time Leaderboard dashboard displayed on the welcome screen.
6. **Easy Customization:** Simply add, remove, or modify categories and questions by editing `questions.json`.
7. **Robust Input Handling:** Gracefully manages empty fields, missing assets, and malformed files.

---

## Folder Structure

```text
Online Quiz Platform/
├── config.py          # Application constants, theme colors, and typography settings
├── database.py        # File I/O operations for questions and score history JSONs
├── quiz.py            # Question and QuizSession logical engine classes
├── main.py            # Tkinter GUI presentation layer and controller logic
├── questions.json     # Quiz questions database
├── scores.json        # Saved scores and attempts list
├── requirements.txt   # Dependencies list (uses standard Python library)
└── README.md          # User manual and documentation
```

---

## Installation

This application has been built entirely using **Python 3 Standard Libraries** (such as `tkinter`, `json`, `os`, and `typing`). No external pip dependencies are required.

### Prerequisites
- Python 3.8 or higher installed on your system.
- Tkinter installed (default on Windows/macOS. For Linux/Ubuntu, install via: `sudo apt-get install python3-tk`).

---

## How to Run

To run the application directly:

1. Clone or download this project folder.
2. Open a terminal/command prompt in the project directory.
3. Execute the launcher script:
   ```bash
   python main.py
   ```

### Running in PyCharm
1. Open PyCharm and select **Open**.
2. Navigate to and select the `Online Quiz Platform` directory.
3. Configure the Python interpreter for the project (Python 3.8+).
4. Right-click on `main.py` and choose **Run 'main'**.
