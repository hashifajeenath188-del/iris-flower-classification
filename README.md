# AI Student Performance Assistant

A beginner-friendly Python + Streamlit mini project that improves a basic Student Grade Calculator.

## Features
- Enter a student's name and subject marks.
- Calculate grades automatically.
- Show average, highest, and lowest marks.
- Display a subject-wise marks chart.
- Generate personalized, rule-based study suggestions.
- Download the results as a CSV report.

> Note: The study suggestions use transparent rules based on marks. This starter project does not call an external generative-AI service.

## Run on your computer

1. Install Python 3.10 or newer.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Install the packages:

   ```bash
   pip install -r requirements.txt
   ```

5. Start the app:

   ```bash
   streamlit run app.py
   ```

6. Open the local address shown in the terminal (usually `http://localhost:8501`).

## Run on Streamlit Community Cloud
1. Upload `app.py`, `requirements.txt`, and `README.md` to a GitHub repository.
2. Sign in to Streamlit Community Cloud using GitHub.
3. Choose **Create app**, select your repository and `app.py`.
4. Deploy the app.

## GitHub repository checklist
- [ ] Create a public repository named `AI-Student-Performance-Assistant`.
- [ ] Upload the three project files.
- [ ] Check that the README displays correctly.
- [ ] Test the app locally or deploy it.
- [ ] Copy the GitHub repository URL for internship submission.

## Example grade scale
- 90–100: S
- 80–89: A+
- 70–79: A
- 60–69: B+
- 50–59: B
- Below 50: F

You can change the grade scale in `app.py` if your college or internship uses a different one.
