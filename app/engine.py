"""Generic CLIPS inference engine wrapper (domain-agnostic)."""

from dataclasses import dataclass
from pathlib import Path
from typing import List, Optional, Tuple
import clips


@dataclass(frozen=True)
class QuestionState:
    """Represents a question fact asserted by the CLIPS knowledge base."""

    attribute: str
    allowed_values: Tuple[str, ...]
    selection_mode: str


@dataclass(frozen=True)
class Recommendation:
    """Represents a conclusion fact inferred by the CLIPS knowledge base."""

    drink: str
    category: str


class ExpertSystemEngine:
    """Thin interface between the GUI layer and the CLIPS knowledge base."""

    def __init__(self, knowledge_base_path: Path) -> None:
        self._kb_path = Path(knowledge_base_path)
        self._env = clips.Environment()
        self._env.load(str(self._kb_path))
        self._history: List[Tuple[str, Tuple[str, ...]]] = []
        self.reset()

    def reset(self) -> None:
        """Reset CLIPS working memory and run initial inference."""
        self._history.clear()
        self._env.reset()
        self._env.run()

    def _assert_user_answers(self, attribute: str, values: Tuple[str, ...]) -> None:
        template = self._env.find_template("user-answer")
        for val in values:
            template.assert_fact(
                attribute=clips.Symbol(attribute),
                value=clips.Symbol(val),
            )

    def submit_answer(self, attribute: str, values: List[str]) -> None:
        """Assert user answer symbol(s) into CLIPS working memory and run inference."""
        cleaned = tuple(values)
        self._history.append((attribute, cleaned))
        self._assert_user_answers(attribute, cleaned)
        self._env.run()

    def go_back(self) -> bool:
        """Step back one question by replaying prior answers cleanly in CLIPS."""
        if not self._history:
            return False
        self._history.pop()
        self._env.reset()
        for attr, vals in self._history:
            self._assert_user_answers(attr, vals)
        self._env.run()
        return True

    def get_history(self) -> List[Tuple[str, Tuple[str, ...]]]:
        """Return list of (attribute, (value, ...)) answers given so far."""
        return list(self._history)

    def get_current_question(self) -> Optional[QuestionState]:
        """Read the active current-question fact from CLIPS working memory."""
        for fact in self._env.facts():
            if fact.template.name == "current-question":
                return QuestionState(
                    attribute=str(fact["attribute"]),
                    allowed_values=tuple(str(v) for v in fact["allowed-values"]),
                    selection_mode=str(fact["selection-mode"]),
                )
        return None

    def get_recommendations(self) -> List[Recommendation]:
        """Read all recommendation facts inferred by CLIPS."""
        results: List[Recommendation] = []
        for fact in self._env.facts():
            if fact.template.name == "recommendation":
                results.append(
                    Recommendation(
                        drink=str(fact["drink"]),
                        category=str(fact["category"]),
                    )
                )
        return results
