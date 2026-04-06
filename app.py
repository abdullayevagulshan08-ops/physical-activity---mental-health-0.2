import streamlit as st
import json

# Load questions
with open("questions.json") as f:
    data = json.load(f)

questions = data["questions"]

st.title("Exercise and Mental Well-being Survey")

# User info
name = st.text_input("Name")
surname = st.text_input("Surname")
student_id = st.text_input("Student ID")

answers = []
total_score = 0

# Questions
for i, q in enumerate(questions):
    st.subheader(f"Q{i+1}: {q['question']}")
    
    options = [opt["text"] for opt in q["options"]]
    choice = st.radio("", options, key=i)
    
    selected_option = next(opt for opt in q["options"] if opt["text"] == choice)
    
    total_score += selected_option["score"]
    
    answers.append({
        "question": q["question"],
        "selected_option": selected_option["text"],
        "score": selected_option["score"]
    })

# Result function
def get_result(score):
    if 0 <= score <= 15:
        return "Very Low Mental Fatigue"
    elif 16 <= score <= 30:
        return "Low Mental Fatigue"
    elif 31 <= score <= 45:
        return "Moderate Mental Fatigue"
    else:
        return "High Mental Fatigue"

# Submit
if st.button("Submit"):
    result = get_result(total_score)
    
    st.success("Survey Completed!")
    st.write("Total Score:", total_score)
    st.write("Result:", result)

    output = {
        "name": name,
        "surname": surname,
        "student_id": student_id,
        "total_score": total_score,
        "result": result,
        "answers": answers
    }

    st.json(output)