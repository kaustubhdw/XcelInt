# main.py
from pathlib import Path
from langgraph.graph import StateGraph, END, START
from typing import TypedDict
from model import model
import pandas as pd


question_bank = pd.read_excel("excel_interview_bank_100.xlsx")
question_bank.columns = question_bank.columns.str.strip()


question_bank.columns = question_bank.columns.str.strip()


class Interviewer(TypedDict):
    role: str
    name_candidate: str
    experience: int
    skills: list[str]
    questions_asked: list[str]
    answers_given: list[str]
    evaluations: list[str]
    current_q: int
    max_q: int
    expected_answers: list[str]
    categories: list[str]


def intro(state: Interviewer) -> Interviewer:
    return state


def _get_cell_safe(row: pd.Series, candidates):
    """Return first non-null value among candidate column names in row; else ''"""
    for c in candidates:
        if c in row.index and pd.notna(row[c]):
            return str(row[c])
    return ""


def ask_question(state: Interviewer) -> Interviewer:
    if state["current_q"] >= state["max_q"]:
        return state

    idx = state["current_q"]
    if idx < 0 or idx >= len(question_bank):
        return state

    row = question_bank.iloc[idx]

    question = _get_cell_safe(row, ["Question", "question", "Q", "q"])
    expected = _get_cell_safe(
        row,
        ["Expected Formula/Approach", "Model Answer", "Expected", "Expected Answer"]
    )
    category = _get_cell_safe(row, ["Category", "category", "Topic"])

    state["questions_asked"].append(question)
    state["expected_answers"].append(expected)
    state["categories"].append(category)

    return state


def evaluate_answer(state: Interviewer) -> Interviewer:
    """Evaluate last answer using model(). App increments current_q."""
    if not state["questions_asked"]:
        return state

    last_q = state["questions_asked"][-1]
    last_a = state["answers_given"][-1]
    expected = state["expected_answers"][-1]
    category = state["categories"][-1]

    eval_prompt = f"""
You are an expert Excel interviewer. Evaluate the candidate's answer.

Category: {category}
Question: {last_q}
Expected Formula/Approach: {expected}
Candidate Answer: {last_a}

Provide:
- A short structured evaluation (Correctness, Efficiency, Explanation, Practicality) optionally as scores/comments.
- A 1-2 sentence summary with strengths and improvements.
"""
    try:
        evaluation = model(eval_prompt).strip()
    except Exception as e:
        evaluation = f"Evaluation failed: {e}"

    state["evaluations"].append(evaluation)
    # move to next question index
    state["current_q"] += 1
    return state


def feedback(state: Interviewer) -> Interviewer:
    transcript = "\n".join(
        f"Q{i+1} ({cat}): {q}\nA{i+1}: {a}"
        for i, (q, a, cat) in enumerate(
            zip(state["questions_asked"], state["answers_given"], state["categories"])
        )
    )

    evals = "\n".join(
        f"Q{i+1} Evaluation: {e}"
        for i, e in enumerate(state["evaluations"])
    )

    summary_prompt = f"""
You are an Excel interview evaluator.

Candidate role: {state['role']}
Candidate name: {state['name_candidate']}

Transcript:
{transcript}

Evaluations:
{evals}

Provide structured final feedback with:
- Strengths (2-4 bullet points)
- Weaknesses (2-4 bullet points)
- Overall impression (1 sentence)
- Recommendation (Hire / Maybe / No Hire)
Also, if possible, provide average scores for Correctness, Efficiency, Explanation, Practicality based on the per-question evaluations.
"""

    try:
        final_feedback = model(summary_prompt).strip()
    except Exception as e:
        final_feedback = f"Final feedback generation failed: {e}"

    state["evaluations"].append("FINAL_FEEDBACK: " + final_feedback)
    return state


def end(state: Interviewer) -> Interviewer:
    return state


graph = StateGraph(Interviewer)
graph.add_node("intro", intro)
graph.add_node("ask_question", ask_question)
graph.add_node("evaluate_answer", evaluate_answer)
graph.add_node("feedback", feedback)
graph.add_node("end_node", end)

graph.add_edge(START, "intro")
graph.add_edge("intro", "ask_question")
graph.add_edge("ask_question", "evaluate_answer")


def should_continue(state: Interviewer) -> str:
    return "ask_question" if state["current_q"] < state["max_q"] else "feedback"


graph.add_conditional_edges("evaluate_answer", should_continue)
graph.add_edge("feedback", "end_node")
graph.add_edge("end_node", END)

app = graph.compile()
