"""
Database module for the Online Quiz Platform.
Handles reading and writing of JSON files for questions and scores.
"""

import json
import os
from typing import Dict, List, Any
import config

def load_questions() -> Dict[str, Any]:
    """
    Loads all quiz questions from the questions JSON file.
    
    Returns:
        Dict[str, Any]: A dictionary where keys are categories and values are list of questions.
                        Returns an empty dictionary if the file does not exist or is invalid.
    """
    if not os.path.exists(config.QUESTIONS_FILE):
        return {}
    
    try:
        with open(config.QUESTIONS_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, dict):
                return data
            return {}
    except (json.JSONDecodeError, OSError):
        return {}

def load_scores() -> List[Dict[str, Any]]:
    """
    Loads all saved scores from the scores JSON file.
    
    Returns:
        List[Dict[str, Any]]: A list of dictionaries, each representing a user score entry.
    """
    if not os.path.exists(config.SCORES_FILE):
        return []
    
    try:
        with open(config.SCORES_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, list):
                return data
            return []
    except (json.JSONDecodeError, OSError):
        return []

def save_score(player_name: str, category: str, correct: int, total: int, percentage: float) -> bool:
    """
    Saves a new score entry to the scores JSON file.
    
    Args:
        player_name (str): The name of the user.
        category (str): The quiz category selected.
        correct (int): Count of correct answers.
        total (int): Total questions.
        percentage (float): Percentage score.
        
    Returns:
        bool: True if saving succeeded, False otherwise.
    """
    if not player_name.strip():
        player_name = "Anonymous"
        
    score_entry = {
        "player_name": player_name.strip(),
        "category": category,
        "correct": correct,
        "total": total,
        "percentage": round(percentage, 2)
    }
    
    scores = load_scores()
    scores.append(score_entry)
    
    try:
        # Create directory if it doesn't exist
        os.makedirs(os.path.dirname(config.SCORES_FILE), exist_ok=True)
        with open(config.SCORES_FILE, "w", encoding="utf-8") as f:
            json.dump(scores, f, indent=4, ensure_ascii=False)
        return True
    except OSError:
        return False
