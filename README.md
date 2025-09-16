# ExcelHire AI – AI-Powered Excel Mock Interviewer

## Overview
ExcelHire AI is an AI-powered mock interviewer designed to assess candidates’ Excel skills such as formulas, PivotTables, VBA, and scenario-based problem-solving.  
The system automates Excel interviews to save time for hiring managers, ensure consistency, and provide structured feedback to candidates.

---

## Problem Statement
Our company is expanding rapidly across Finance, Operations, and Data Analytics divisions. Advanced proficiency in Microsoft Excel is a critical requirement, but manual technical interviews are slow, inconsistent, and consume valuable time from senior analysts.  

ExcelHire AI solves this by:
- Automating Excel skill interviews with an AI agent.
- Ensuring structured, consistent evaluations.
- Delivering final feedback reports for decision-making.

---

## Features
- Structured interview flow (intro → Q&A → evaluation → feedback).
- Dynamic question bank (from Excel file).
- Intelligent evaluation of answers using LLM.
- Feedback report with strengths, weaknesses, and recommendation.
- Support for candidate resume upload (planned).
- Support for company job description upload (planned).
- Extendable to voice input/output (using gTTS and Whisper).

---

## Technology Choices
- **LLM:** Google Gemini (free API, reliable for evaluations).  
- **Frameworks:**  
  - LangChain (chains, LLM tools).  
  - LangGraph (state and workflow-based interviewer).  
  - Streamlit (simple web UI).  
- **Storage:** Pandas with Excel-based question bank (SQLite can be used for persistence).  

These were chosen for simplicity, flexibility, and cost-effectiveness.

---

## Future Improvements
- Candidate resume upload → interviewer can ask resume-specific questions.  
- Company job description upload → allows automated comparison between candidate and role requirements.  
- Voice support → gTTS for output, Whisper for input.  
- Persistent storage in SQLite or PostgreSQL for transcripts and feedback.  
- Role-based question banks (Finance Analyst, Data Analyst, Operations Manager, etc.).  

---

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/excelhire-ai.git
   cd excelhire-ai
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # on Linux/Mac
   venv\Scripts\activate     # on Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Add your Gemini API key:
   Create a `.env` file in the project root:
   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

5. Place your Excel question bank in the root folder as:
   ```
   excel_interview_bank_100.xlsx
   ```

---

## Running the Project

1. Start the Streamlit app:
   ```bash
   streamlit run app.py
   ```

2. Open the browser at:
   ```
   http://localhost:8501
   ```

3. Enter candidate details → Start Interview → Answer questions → Get feedback.

---

## Project Structure
```
├── app.py                  # Streamlit UI
├── main.py                 # Interview logic (LangGraph workflow)
├── model.py                # Gemini model wrapper
├── excel_interview_bank_100.xlsx  # Question bank
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
```

---

## Sample Transcript (Example)
```
Q1 (Formulas): Write a formula to find duplicate values in a column.
A1: I would use =COUNTIF(A:A, A2) > 1
Evaluation: Correct formula, clear explanation, practical.

Q2 (PivotTables): How do you create a pivot table for sales by region?
A2: Go to Insert → PivotTable, choose region field in rows, sales in values.
Evaluation: Good step-by-step, correct, but could mention filters.

Final Feedback:
- Strengths: Solid Excel fundamentals, confident explanations.
- Weaknesses: Needs more detail on advanced use cases.
- Overall Impression: Promising candidate with good applied skills.
- Recommendation: Hire
```

---

## License
This project is licensed under the MIT License. Feel free to use, modify, and share.

---
