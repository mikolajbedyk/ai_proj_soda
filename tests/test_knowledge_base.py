"""Exhaustive automated verification of the CLIPS knowledge base and resources."""

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from app.engine import ExpertSystemEngine

KB_PATH = ROOT / "knowledge_base" / "soda_advisor.clp"
TEXTS_PATH = ROOT / "resources" / "texts.json"


def test_clp_compliance() -> None:
    """Verify the CLIPS file obeys all course constraints (no if/loops/deffacts/salience)."""
    content = KB_PATH.read_text(encoding="utf-8")
    # Strip comments
    code_lines = [line.split(";")[0] for line in content.splitlines()]
    code = "\n".join(code_lines).lower()

    forbidden = ["(if ", "(while ", "(loop-for-count", "(deffacts", "(salience"]
    for token in forbidden:
        assert token not in code, f"Forbidden construct found in CLIPS file: {token}"
    print("[PASS] CLIPS static compliance check (zero if/loops/deffacts/salience)")


def test_exhaustive_decision_tree() -> None:
    """DFS all paths in the CLIPS knowledge base and verify JSON resource coverage."""
    with open(TEXTS_PATH, "r", encoding="utf-8") as fh:
        texts = json.load(fh)

    visited_questions = set()
    visited_drinks = set()
    visited_categories = set()
    leaf_paths = []

    def dfs(path: list[tuple[str, str]]) -> None:
        engine = ExpertSystemEngine(KB_PATH)
        for attr, val in path:
            engine.submit_answer(attr, [val])

        # Verify at most 1 current-question fact exists
        q_facts = [
            f for f in engine._env.facts() if f.template.name == "current-question"
        ]
        recs = engine.get_recommendations()

        if recs:
            assert len(q_facts) == 0, f"Path {path} has both question and recommendations!"
            for rec in recs:
                visited_drinks.add(rec.drink)
                visited_categories.add(rec.category)
                assert rec.drink in texts["drinks"], f"Missing drink in texts.json: {rec.drink}"
                assert rec.category in texts["categories"], f"Missing category: {rec.category}"
                for lang in ("en", "pl"):
                    assert texts["drinks"][rec.drink].get(lang), f"Missing {lang} desc for {rec.drink}"
                    assert texts["categories"][rec.category].get(lang), f"Missing {lang} for {rec.category}"
            leaf_paths.append((path, [r.drink for r in recs]))
            return

        assert len(q_facts) == 1, f"Path {path} ended with {len(q_facts)} questions and 0 recommendations!"
        q = engine.get_current_question()
        assert q is not None
        visited_questions.add(q.attribute)
        assert q.attribute in texts["questions"], f"Missing question in texts.json: {q.attribute}"
        for lang in ("en", "pl"):
            assert texts["questions"][q.attribute].get(lang), f"Missing {lang} for question {q.attribute}"

        for val in q.allowed_values:
            assert val in texts["options"], f"Missing option in texts.json: {val}"
            dfs(path + [(q.attribute, val)])

    dfs([])

    assert len(visited_questions) == 28, f"Expected 28 questions, got {len(visited_questions)}"
    assert len(leaf_paths) == 29, f"Expected 29 leaf outcomes, got {len(leaf_paths)}"
    print(
        f"[PASS] Exhaustive DFS: {len(visited_questions)} questions, "
        f"{len(leaf_paths)} leaf outcomes, {len(visited_drinks)} unique drinks, "
        f"{len(visited_categories)} categories — all verified in EN & PL!"
    )


def test_back_and_reset() -> None:
    """Verify go_back() and reset() preserve clean CLIPS state."""
    engine = ExpertSystemEngine(KB_PATH)
    q1 = engine.get_current_question()
    assert q1 is not None and q1.attribute == "in-mexico"

    engine.submit_answer("in-mexico", ["no"])
    q2 = engine.get_current_question()
    assert q2 is not None and q2.attribute == "pwn-noobs"

    engine.submit_answer("pwn-noobs", ["yes"])
    recs = engine.get_recommendations()
    assert len(recs) == 4

    assert engine.go_back() is True
    assert engine.get_recommendations() == []
    assert engine.get_current_question().attribute == "pwn-noobs"

    engine.reset()
    assert engine.get_history() == []
    assert engine.get_current_question().attribute == "in-mexico"
    print("[PASS] Back navigation and reset verified")


if __name__ == "__main__":
    test_clp_compliance()
    test_exhaustive_decision_tree()
    test_back_and_reset()
    print("\nALL TESTS PASSED!")
