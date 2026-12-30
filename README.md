# 🧠 AI Resume Analyzer

An NLP-based resume analysis application that evaluates uploaded resumes against predefined technical skill profiles for multiple job roles.

The application extracts resume content, identifies relevant technical skills, calculates keyword and TF-IDF-based similarity scores, recommends the best-matching roles, and provides suggestions for improving the resume.

## 🚀 Features

- 📄 Supports **PDF** and **DOCX** resume uploads
- 🔍 Extracts and processes resume text automatically
- 🎯 Matches resumes against predefined technical job-role profiles
- 🏆 Displays the **Top 3 matching roles**
- 📌 Calculates a weighted **keyword match score**
- 🤖 Uses **TF-IDF and cosine similarity** for text similarity analysis
- ✅ Identifies matched technical skills
- ❌ Identifies missing skills for each role
- 💡 Provides rule-based resume improvement suggestions
- 📊 Displays role-match scores using Streamlit progress indicators

## 🎯 Supported Job Roles

The current version evaluates resumes for the following roles:

- Data Scientist
- AI Engineer
- Web Developer
- Data Analyst
- Software Engineer
- DevOps Engineer
- Cybersecurity Analyst

Each role is associated with a predefined set of relevant technical skills.

## ⚙️ How It Works

### 1. Resume Upload

The user uploads a resume in either **PDF** or **DOCX** format through the Streamlit interface.

### 2. Text Extraction

The application extracts textual content from the uploaded resume using:

- **PyPDF2** for PDF files
- **python-docx** for DOCX files

The extracted text is converted to lowercase before analysis.

### 3. Skill Matching

For each supported job role, the application checks the resume for predefined technical skills.

Selected core skills such as Python, Machine Learning, and Deep Learning receive additional weight in the current scoring system.

### 4. Keyword Score

A weighted keyword score is calculated according to the technical skills detected in the resume.

### 5. TF-IDF Similarity

The application converts the resume text and role-related skill text into numerical vectors using **TF-IDF (Term Frequency-Inverse Document Frequency)**.

It then uses **cosine similarity** to estimate the textual similarity between the resume and the role's skill profile.

### 6. Combined Role-Match Score

The current scoring heuristic combines:

- **70% Weighted Keyword Score**
- **30% TF-IDF Similarity Score**

The resulting score is used to rank the supported roles.

### 7. Recommendations

The application displays:

- Top 3 matching roles
- Matched skills
- Missing skills
- Keyword score
- Similarity score
- Overall role-match score
- Resume improvement suggestions

## 🛠️ Technologies Used

- **Python**
- **Streamlit**
- **Natural Language Processing (NLP)**
- **TF-IDF**
- **Cosine Similarity**
- **Scikit-learn**
- **PyPDF2**
- **python-docx**

## 📁 Project Structure

```text
AI-Resume-Analyzer/
│
├── app.py          # Streamlit application and resume analysis logic
├── skills.py       # Job roles and predefined technical skill sets
├── requirements.txt
├── .gitignore
└── README.md
```

## 💻 Installation

### 1. Clone the repository

```bash
git clone https://github.com/Soham26651/AI-Resume-Analyzer.git
cd AI-Resume-Analyzer
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

On macOS/Linux:

```bash
source .venv/bin/activate
```

### 3. Install the required packages

```bash
pip install -r requirements.txt
```

## ▶️ Run the Application

Run the Streamlit application using:

```bash
streamlit run app.py
```

If the `streamlit` command is not available directly, you can use:

```bash
python -m streamlit run app.py
```

The application will then open in your browser.

## 📸 Screenshots

Application screenshots will be added to demonstrate the resume upload, role-matching results, skill analysis, and recommendations.

## ⚠️ Limitations

This project is an educational resume-analysis tool and **does not reproduce or represent the scoring systems used by commercial Applicant Tracking Systems (ATS)**.

The current implementation:

- Uses predefined skill lists for supported job roles
- Uses heuristic weights for selected skills
- Uses substring-based skill detection
- Uses a fixed 70/30 scoring formula
- Does not analyze a user-provided job description
- May not extract text correctly from scanned or image-based PDFs
- Does not evaluate many contextual factors considered during real recruitment

Therefore, the generated scores should be interpreted as **role-match indicators**, not actual ATS scores or hiring predictions.

## 🔮 Future Improvements

Possible improvements include:

- Job-description-based resume matching
- More robust NLP-based skill extraction
- Improved phrase and keyword detection
- Support for scanned resumes using OCR
- Additional job roles and configurable skill profiles
- Resume section detection
- More advanced recommendation generation
- Automated testing
- Improved scoring methodology
- Application deployment for online access

## 📌 Disclaimer

This project was developed for educational and learning purposes. The generated scores and recommendations are heuristic estimates and should not be considered professional recruitment or hiring assessments.
