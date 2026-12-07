
import streamlit as st
import cv2
import pytesseract
import re
import numpy as np
import fitz
from PIL import Image
from io import BytesIO


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


# ============================================================
# SESSION STATE
# ============================================================

defaults = {
    "page": "Home",
    "resume_image": None,
    "uploaded_bytes": None,
    "file_type": None,
    "uploaded_name": None,
    "ocr_data": None,
    "ocr_dic": None,
    "info_result": None,
    "keyword_result": None
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ============================================================
# CSS
# ============================================================

st.markdown("""
<style>
.stApp {
    background-color: #F4F7FB;
}

h1, h2, h3 {
    color: #0B1F3A;
}

.stButton button {
    background-color: #0B1F3A;
    color: white;
    border-radius: 8px;
    border: none;
    min-height: 45px;
}

.stButton button:hover {
    background-color: #173D69;
    color: white;
}
</style>
""", unsafe_allow_html=True)


# ============================================================
# OCR FUNCTION - IMAGE AND PDF
# ============================================================

def perform_ocr(file_bytes, file_type):

    all_text = []
    all_dic = None

    # ---------------- PDF PROCESSING ----------------

    if file_type == "pdf":

        try:
            pdf = fitz.open(
                stream=file_bytes,
                filetype="pdf"
            )

            if len(pdf) == 0:
                st.error("The PDF contains no pages.")
                return False

            for page in pdf:

                pix = page.get_pixmap(
                    matrix=fitz.Matrix(1.5, 1.5),
                    alpha=False
                )

                image = Image.open(
                    BytesIO(pix.tobytes("png"))
                )

                resume = cv2.cvtColor(
                    np.array(image),
                    cv2.COLOR_RGB2BGR
                )

                resume = cv2.cvtColor(
                    resume,
                    cv2.COLOR_BGR2GRAY
                )

                resume = cv2.resize(
                    resume,
                    None,
                    fx=2,
                    fy=2,
                    interpolation=cv2.INTER_CUBIC
                )

                data = pytesseract.image_to_string(resume)
                all_text.append(data)

                dic = pytesseract.image_to_data(
                    resume,
                    output_type=pytesseract.Output.DICT
                )

                if all_dic is None:

                    all_dic = {
                        key: list(value)
                        for key, value in dic.items()
                    }

                else:

                    for key in dic:
                        all_dic[key].extend(dic[key])

            pdf.close()

        except Exception as e:
            st.error(f"Unable to process PDF: {e}")
            return False

    # ---------------- IMAGE PROCESSING ----------------

    else:

        image_array = np.frombuffer(
            file_bytes,
            np.uint8
        )

        resume = cv2.imdecode(
            image_array,
            cv2.IMREAD_COLOR
        )

        if resume is None:
            st.error("Unable to read the uploaded image.")
            return False

        resume = cv2.cvtColor(
            resume,
            cv2.COLOR_BGR2GRAY
        )

        resume = cv2.resize(
            resume,
            None,
            fx=3,
            fy=3,
            interpolation=cv2.INTER_CUBIC
        )

        data = pytesseract.image_to_string(resume)
        all_text.append(data)

        all_dic = pytesseract.image_to_data(
            resume,
            output_type=pytesseract.Output.DICT
        )

    st.session_state.ocr_data = "\n".join(all_text)
    st.session_state.ocr_dic = all_dic

    return True


# ============================================================
# SHARED OCR
# ============================================================

def ensure_ocr():

    if (
        st.session_state.ocr_data is None
        or st.session_state.ocr_dic is None
    ):

        if st.session_state.resume_image is None:
            st.error("Please upload your resume first.")
            return False

        return perform_ocr(
            st.session_state.resume_image,
            st.session_state.file_type
        )

    return True


# ============================================================
# RESUME INFORMATION EXTRACTION
# ============================================================

def extract_resume_information(data):

    email_pattern = (
        r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    )

    phone_pattern = r'(?:\+91[\s-]?)?[6-9]\d{9}'

    email = re.findall(
        email_pattern,
        data,
        re.IGNORECASE
    )

    phone = re.findall(
        phone_pattern,
        data
    )

    linkedin = []
    github = []

    for line in data.splitlines():

        linkedin_pattern = (
            r'(?:https?://)?(?:www\.)?'
            r'linkedin\s*\.\s*com\s*/\s*in\s*/\s*'
            r'([A-Za-z0-9_-]+)'
        )

        github_pattern = (
            r'(?:https?://)?(?:www\.)?'
            r'github\s*\.\s*com\s*/\s*'
            r'([A-Za-z0-9_-]+)'
        )

        linkedin_matches = re.findall(
            linkedin_pattern,
            line,
            re.IGNORECASE
        )

        github_matches = re.findall(
            github_pattern,
            line,
            re.IGNORECASE
        )

        for username in linkedin_matches:
            linkedin.append(
                "https://www.linkedin.com/in/" + username
            )

        for username in github_matches:
            github.append(
                "https://github.com/" + username
            )

    return {
        "Email": list(dict.fromkeys(email)),
        "Phone": list(dict.fromkeys(phone)),
        "LinkedIn": list(dict.fromkeys(linkedin)),
        "GitHub": list(dict.fromkeys(github))
    }


# ============================================================
# JD KEYWORDS
# ============================================================

JD = [
    "Python", "SQL", "R", "NumPy", "Pandas",
    "Matplotlib", "Seaborn", "Scikit-learn",
    "Statistics", "Probability", "Linear Algebra",
    "Calculus", "Data Preprocessing", "Data Cleaning",
    "EDA", "Data Visualization", "Feature Engineering",
    "Feature Selection", "Machine Learning",
    "Supervised Learning", "Unsupervised Learning",
    "Classification", "Regression", "Clustering",
    "Linear Regression", "Logistic Regression",
    "Decision Trees", "Random Forest", "KNN",
    "Naive Bayes", "SVM", "K-Means",
    "Gradient Boosting", "XGBoost",
    "Model Training", "Model Testing",
    "Model Evaluation", "Cross Validation",
    "Hyperparameter Tuning", "Feature Scaling",
    "PCA", "Accuracy", "Precision", "Recall",
    "F1 Score", "Confusion Matrix", "ROC-AUC",
    "Predictive Modeling", "Predictive Analytics",
    "Time Series", "Deep Learning",
    "ANN", "CNN", "NLP", "Tokenization",
    "Stemming", "Lemmatization", "TF-IDF",
    "Sentiment Analysis", "Power BI", "Tableau",
    "Excel", "MySQL", "PostgreSQL",
    "Jupyter Notebook", "Google Colab",
    "Git", "GitHub", "Streamlit",
    "Deployment", "Flask", "FastAPI",
    "AWS", "Azure", "GCP", "Big Data",
    "Spark", "ETL", "Data Warehousing",
    "Data Pipelines"
]


# ============================================================
# JD KEYWORD ANALYSIS
# ============================================================

def analyse_keywords(dic):

    count = 0
    kw = []

    n = len(dic["text"])
    num = len(JD)

    for j in JD:

        for i in range(n):

            if (
                j.lower() == dic["text"][i].lower()
                and float(dic["conf"][i]) >= 50
            ):

                count += 1
                kw.append(dic["text"][i])
                break

    present_keywords = [
        j for j in JD
        if j.lower() in [word.lower() for word in kw]
    ]

    absent_keywords = [
        j for j in JD
        if j.lower() not in [word.lower() for word in kw]
    ]

    percentage = (
        (count / num) * 100
        if num > 0 else 0
    )

    return {
        "present": present_keywords,
        "absent": absent_keywords,
        "count": count,
        "total": num,
        "percentage": percentage
    }


# ============================================================
# HOME PAGE
# ============================================================

if st.session_state.page == "Home":

    st.title("Resume Analyzer")

    st.write(
        "Upload your resume to extract personal information "
        "and analyse job description keywords."
    )

    st.markdown("---")

    st.subheader("Upload Your Resume")

    uploaded_file = st.file_uploader(
        "Choose your resume",
        type=["png", "jpg", "jpeg", "pdf"],
        key="main_upload"
    )

    if uploaded_file is not None:

        uploaded_bytes = uploaded_file.getvalue()

        if uploaded_bytes != st.session_state.uploaded_bytes:

            st.session_state.uploaded_bytes = uploaded_bytes
            st.session_state.resume_image = uploaded_bytes

            st.session_state.file_type = (
                uploaded_file.name.split(".")[-1].lower()
            )

            st.session_state.uploaded_name = uploaded_file.name

            st.session_state.ocr_data = None
            st.session_state.ocr_dic = None
            st.session_state.info_result = None
            st.session_state.keyword_result = None

    if st.session_state.resume_image is not None:

        st.success("Resume uploaded successfully!")

        st.markdown("---")

        st.subheader("Uploaded Resume")

        if st.session_state.file_type == "pdf":

            st.info(
                f"Uploaded PDF: {st.session_state.uploaded_name}"
            )

            st.download_button(
                "View / Download PDF",
                data=st.session_state.resume_image,
                file_name=st.session_state.uploaded_name,
                mime="application/pdf"
            )

        else:

            st.image(
                st.session_state.resume_image,
                use_container_width=True
            )

        st.markdown("---")

        st.subheader("Choose an Analysis")

        col1, col2 = st.columns(2)

        with col1:

            if st.button(
                "Resume Information Extractor",
                use_container_width=True
            ):

                st.session_state.page = (
                    "Resume Information Extractor"
                )

                st.rerun()

        with col2:

            if st.button(
                "JD Keyword Detector",
                use_container_width=True
            ):

                st.session_state.page = (
                    "JD Keyword Detector"
                )

                st.rerun()

    else:

        st.info("Please upload your resume to continue.")


# ============================================================
# RESUME INFORMATION EXTRACTOR
# ============================================================

elif st.session_state.page == "Resume Information Extractor":

    st.title("Resume Information Extractor")

    if st.button("← Back to Home"):
        st.session_state.page = "Home"
        st.rerun()

    st.write(
        "Extract Email, Phone, LinkedIn and GitHub "
        "details from your uploaded resume."
    )

    if st.session_state.resume_image is None:

        st.warning(
            "Please upload your resume from the Home page."
        )

    else:

        if st.button(
            "Extract Resume Information",
            use_container_width=True
        ):

            with st.spinner("Extracting resume information..."):

                if ensure_ocr():

                    st.session_state.info_result = (
                        extract_resume_information(
                            st.session_state.ocr_data
                        )
                    )

        if st.session_state.info_result is not None:

            st.markdown("---")
            st.subheader("Extracted Information")

            result = st.session_state.info_result

            for field in [
                "Email",
                "Phone",
                "LinkedIn",
                "GitHub"
            ]:

                values = result[field]

                if values:
                    st.write(
                        f"**{field}:** {', '.join(values)}"
                    )

                else:
                    st.write(
                        f"**{field}:** Not found"
                    )


# ============================================================
# JD KEYWORD DETECTOR
# ============================================================

elif st.session_state.page == "JD Keyword Detector":

    st.title("JD Keyword Detector")

    if st.button("← Back to Home"):
        st.session_state.page = "Home"
        st.rerun()

    st.write(
        "Analyse your resume against the predefined "
        "job description keyword list."
    )

    if st.session_state.resume_image is None:

        st.warning(
            "Please upload your resume from the Home page."
        )

    else:

        if st.button(
            "Analyse JD Keywords",
            use_container_width=True
        ):

            with st.spinner("Analysing resume keywords..."):

                if ensure_ocr():

                    st.session_state.keyword_result = (
                        analyse_keywords(
                            st.session_state.ocr_dic
                        )
                    )

        if st.session_state.keyword_result is not None:

            result = st.session_state.keyword_result

            st.markdown("---")
            st.subheader("Keyword Analysis Results")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Present Keywords",
                result["count"]
            )

            col2.metric(
                "Absent Keywords",
                len(result["absent"])
            )

            col3.metric(
                "Match Percentage",
                f'{result["percentage"]:.2f}%'
            )

            st.progress(
                min(100, int(result["percentage"]))
            )

            st.markdown("---")

            col1, col2 = st.columns(2)

            with col1:

                st.subheader("Present Keywords")

                if result["present"]:

                    for keyword in result["present"]:
                        st.write("✅", keyword)

                else:
                    st.write("No matching keywords found.")

            with col2:

                st.subheader("Absent Keywords")

                if result["absent"]:

                    for keyword in result["absent"]:
                        st.write("❌", keyword)

                else:
                    st.write("All keywords found!")
