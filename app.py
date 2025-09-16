# app.py
import streamlit as st
import main  # your main.py

if "state" not in st.session_state:
    st.session_state.state = {
        "role": "Excel Analyst",
        "name_candidate": "",
        "experience": 0,
        "skills": [],
        "questions_asked": [],
        "answers_given": [],
        "evaluations": [],
        "current_q": 0,
        "max_q": 5,
        "expected_answers": [],
        "categories": [],
    }
    st.session_state.started = False
    st.session_state.finished = False

def run_node(node_name):
    if node_name == "intro":
        st.session_state.state = main.intro(st.session_state.state)
    elif node_name == "ask_question":
        st.session_state.state = main.ask_question(st.session_state.state)
    elif node_name == "evaluate_answer":
        st.session_state.state = main.evaluate_answer(st.session_state.state)
    elif node_name == "feedback":
        st.session_state.state = main.feedback(st.session_state.state)
    elif node_name == "end_node":
        st.session_state.state = main.end(st.session_state.state)

st.title("📊 Excel Mock Interview")

# Start screen
if not st.session_state.started:
    st.subheader("Start Interview")

    st.session_state.state["name_candidate"] = st.text_input("Candidate Name", "")
    st.session_state.state["role"] = st.text_input("Role", "Excel Analyst")
    st.session_state.state["experience"] = st.number_input("Experience (years)", 0, 50, 2)
    skills_str = st.text_input("Skills (comma separated)", "Excel, PivotTables, VBA")
    st.session_state.state["skills"] = [s.strip() for s in skills_str.split(",") if s.strip()]
    st.session_state.state["max_q"] = st.number_input("Max Questions", 1, 50, 5)

    if st.button("Start Interview"):
        st.session_state.state.update({
            "questions_asked": [],
            "answers_given": [],
            "evaluations": [],
            "current_q": 0,
            "expected_answers": [],
            "categories": [],
        })
        run_node("intro")
        st.session_state.started = True
        st.rerun()

elif not st.session_state.finished:
    state = st.session_state.state
    q_idx = state["current_q"]


    if q_idx >= state["max_q"]:
        run_node("feedback")
        st.session_state.finished = True
        st.rerun()

    if len(state["questions_asked"]) == q_idx:
        try:
            run_node("ask_question")
        except Exception as e:
            st.error(f"Failed to load question #{q_idx+1}: {e}")
            st.session_state.finished = True
            st.rerun()

    if q_idx < len(state["questions_asked"]):
        question = state["questions_asked"][q_idx]
        category = state["categories"][q_idx] if q_idx < len(state["categories"]) else "General"
        if q_idx >= len(state["answers_given"]):
            state["answers_given"].append("")

        st.subheader(f"Question {q_idx+1} ({category})")
        st.write(question)

        answer = st.text_area("Your Answer", value=state["answers_given"][q_idx], key=f"ans_{q_idx}")

        if st.button("Submit Answer", key=f"submit_{q_idx}"):
            state["answers_given"][q_idx] = answer
            try:
                run_node("evaluate_answer")
            except Exception as e:
                st.error(f"Evaluation failed: {e}")
            st.rerun()
    else:
        st.info("No question available. Ending interview.")
        run_node("feedback")
        st.session_state.finished = True
        st.rerun()

# Finished
else:
    st.subheader("✅ Final Feedback")
    final_eval = [e for e in st.session_state.state["evaluations"] if isinstance(e, str) and e.startswith("FINAL_FEEDBACK:")]
    if final_eval:
        st.text_area("Feedback", final_eval[-1].replace("FINAL_FEEDBACK: ", ""), height=300)
    else:
        try:
            run_node("feedback")
            final_eval = [e for e in st.session_state.state["evaluations"] if isinstance(e, str) and e.startswith("FINAL_FEEDBACK:")]
            if final_eval:
                st.text_area("Feedback", final_eval[-1].replace("FINAL_FEEDBACK: ", ""), height=300)
        except Exception as e:
            st.error(f"Failed to generate final feedback: {e}")

    if st.button("Restart"):
        st.session_state.clear()
        st.rerun()
