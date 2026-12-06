import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="AI Student Performance Assistant", page_icon="🎓", layout="centered")

st.title("🎓 AI Student Performance Assistant")
st.write("Enter student marks to calculate grades, review performance, and get personalized study suggestions.")

st.sidebar.header("Student Details")
student_name = st.sidebar.text_input("Student name", "Student")
subjects_text = st.sidebar.text_area(
    "Subjects (one per line)",
    "Python\nMathematics\nComputer Science\nEnglish"
)
subjects = [s.strip() for s in subjects_text.splitlines() if s.strip()]

st.subheader("Enter Marks")
st.caption("Enter marks out of 100 for each subject.")

marks = {}
for subject in subjects:
    marks[subject] = st.number_input(
        f"{subject} marks",
        min_value=0,
        max_value=100,
        value=75,
        step=1,
        key=f"mark_{subject}"
    )

def grade_for(mark):
    if mark >= 90:
        return "S"
    elif mark >= 80:
        return "A+"
    elif mark >= 70:
        return "A"
    elif mark >= 60:
        return "B+"
    elif mark >= 50:
        return "B"
    return "F"

def study_tip(mark):
    if mark >= 90:
        return "Excellent work! Keep practising and try advanced questions."
    elif mark >= 80:
        return "Very good. Revise key concepts and practise exam-style questions."
    elif mark >= 70:
        return "Good progress. Practise more problems to improve consistency."
    elif mark >= 60:
        return "Review the topics you find difficult and solve short exercises daily."
    elif mark >= 50:
        return "Spend extra time on the basics. Ask questions and practise regularly."
    return "Start with the fundamentals, study in small steps, and ask a teacher for help."

if st.button("Analyze Performance", type="primary", use_container_width=True):
    if not subjects:
        st.error("Please enter at least one subject.")
    else:
        result = pd.DataFrame({
            "Subject": list(marks.keys()),
            "Marks": list(marks.values())
        })
        result["Grade"] = result["Marks"].apply(grade_for)
        result["Study Suggestion"] = result["Marks"].apply(study_tip)

        average = result["Marks"].mean()
        st.subheader(f"📊 Results for {student_name or 'Student'}")
        c1, c2, c3 = st.columns(3)
        c1.metric("Average", f"{average:.1f}/100")
        c2.metric("Highest", f"{result['Marks'].max()}/100")
        c3.metric("Lowest", f"{result['Marks'].min()}/100")

        st.dataframe(result, use_container_width=True, hide_index=True)

        st.subheader("📈 Marks Chart")
        chart_data = result.set_index("Subject")["Marks"]
        st.bar_chart(chart_data, y_label="Marks")

        st.subheader("💡 Personalized Study Suggestions")
        for _, row in result.iterrows():
            with st.expander(f"{row['Subject']} — {row['Marks']}/100 ({row['Grade']})"):
                st.write(row["Study Suggestion"])

        st.success("Analysis completed. Use the Download Report button to save the results.")
        csv = result.to_csv(index=False).encode("utf-8")
        st.download_button(
            "⬇️ Download Result Report (CSV)",
            data=csv,
            file_name="student_performance_report.csv",
            mime="text/csv",
            use_container_width=True
        )

st.divider()
st.caption("Educational project demo. Suggestions are rule-based study guidance, not a formal assessment.")
