"""
Quiz logic module for the Online Quiz Platform.
Defines Question and QuizSession classes to manage quiz state.
"""

from typing import List, Dict, Any, Optional
import database

class Question:
    """
    Represents a single multiple-choice question.
    """
    def __init__(self, text: str, options: List[str], correct_answer: str):
        self.text = text
        self.options = options
        self.correct_answer = correct_answer

    def is_correct(self, selected_option: str) -> bool:
        """
        Validates if the given option is the correct answer.
        """
        return selected_option.strip().lower() == self.correct_answer.strip().lower()

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Question":
        """
        Factory method to create a Question instance from a dictionary.
        """
        return cls(
            text=data.get("question", ""),
            options=data.get("options", []),
            correct_answer=data.get("correct_answer", "")
        )


class QuizSession:
    """
    Manages the state and logic of an ongoing quiz session.
    """
    def __init__(self, player_name: str, category: str):
        self.player_name = player_name.strip() or "Anonymous"
        self.category = category
        self.questions: List[Question] = []
        self.user_answers: Dict[int, int] = {}  # Maps question_index -> option_index
        self.current_index: int = 0
        
        self._load_session_questions()

    def _load_session_questions(self) -> None:
        """
        Loads questions for the current category from the database.
        """
        all_questions = database.load_questions()
        category_data = all_questions.get(self.category, [])
        self.questions = [Question.from_dict(q) for q in category_data]

    @property
    def total_questions(self) -> int:
        """
        Returns the total number of questions in this session.
        """
        return len(self.questions)

    def get_current_question(self) -> Optional[Question]:
        """
        Returns the question currently active in the UI.
        """
        if 0 <= self.current_index < self.total_questions:
            return self.questions[self.current_index]
        return None

    def select_answer(self, option_index: int) -> None:
        """
        Records the answer index selected by the user for the current question.
        """
        if 0 <= self.current_index < self.total_questions:
            self.user_answers[self.current_index] = option_index

    def get_selected_answer_index(self) -> Optional[int]:
        """
        Returns the index of the answer selected for the current question, if any.
        """
        return self.user_answers.get(self.current_index, None)

    def next_question(self) -> bool:
        """
        Advances to the next question.
        Returns:
            bool: True if advanced, False if already on the last question.
        """
        if self.current_index < self.total_questions - 1:
            self.current_index += 1
            return True
        return False

    def prev_question(self) -> bool:
        """
        Goes back to the previous question.
        Returns:
            bool: True if navigated back, False if already on the first question.
        """
        if self.current_index > 0:
            self.current_index -= 1
            return True
        return False

    def is_first(self) -> bool:
        """
        Checks if the user is on the first question.
        """
        return self.current_index == 0

    def is_last(self) -> bool:
        """
        Checks if the user is on the last question.
        """
        return self.current_index == self.total_questions - 1

    def get_answered_count(self) -> int:
        """
        Returns the number of questions answered so far.
        """
        return len(self.user_answers)

    def calculate_results(self) -> Dict[str, Any]:
        """
        Calculates correct answers, wrong answers, and scores.
        Does not save results (use submit_quiz instead).
        """
        correct_count = 0
        wrong_count = 0
        
        for idx, question in enumerate(self.questions):
            selected_idx = self.user_answers.get(idx)
            if selected_idx is not None and 0 <= selected_idx < len(question.options):
                selected_text = question.options[selected_idx]
                if question.is_correct(selected_text):
                    correct_count += 1
                else:
                    wrong_count += 1
            else:
                # Unanswered is counted as wrong
                wrong_count += 1
                
        total = self.total_questions
        percentage = (correct_count / total * 100) if total > 0 else 0.0
        
        return {
            "player_name": self.player_name,
            "category": self.category,
            "total": total,
            "correct": correct_count,
            "wrong": wrong_count,
            "percentage": percentage
        }

    def submit_quiz(self) -> Dict[str, Any]:
        """
        Calculates score and saves the result to the score database.
        
        Returns:
            Dict[str, Any]: Results dictionary of the session.
        """
        results = self.calculate_results()
        database.save_score(
            player_name=results["player_name"],
            category=results["category"],
            correct=results["correct"],
            total=results["total"],
            percentage=results["percentage"]
        )
        return results
