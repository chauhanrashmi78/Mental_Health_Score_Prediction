
import streamlit as st
import requests
import json
import math


# 1. Page Configuration

st.set_page_config(
    page_title="Student Mental Health Score Prediction",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

API_URL = "https://mental-health-score-prediction-h2n3.onrender.com/predict"


# 2. Session State Initialization

if "prediction" not in st.session_state:
    st.session_state.prediction = None

if "input_data" not in st.session_state:
    st.session_state.input_data = None


# 3. Custom CSS Styling

st.markdown("""
<style>

.stApp {
    background-color: #0E1117;
    color: #F5F7FA;
}

.block-container {
    max-width: 1350px;
    padding-top: 1.5rem;
    padding-bottom: 2rem;
    padding-left: 4%;
    padding-right: 4%;
}

/* Application Header */

.main-heading {
    font-size: clamp(22px, 3vw, 34px);
    font-weight: 750;
    color: #FFFFFF;
    margin-bottom: 8px;
    line-height: 1.3;
    width: 100%;
    white-space: normal;
    overflow-wrap: break-word;
}

.sub-heading {
    font-size: 15px;
    color: #AAB4C3;
    line-height: 1.6;
}

/* Section Headings */

.section-heading {
    font-size: 25px;
    font-weight: 700;
    color: #FFFFFF;
    margin-bottom: 15px;
}

/* Home Page Hero Section */

.hero-card {
    background: linear-gradient(120deg, #172B46, #17243A);
    border: 1px solid #344B69;
    border-radius: 16px;
    padding: 32px;
    margin-top: 15px;
    margin-bottom: 25px;
}

.hero-title {
    color: #FFFFFF;
    font-size: clamp(23px, 3vw, 30px);
    font-weight: 750;
    margin-bottom: 15px;
    line-height: 1.4;
}

.hero-text {
    color: #C5D1E0;
    font-size: 15px;
    line-height: 1.9;
}

/* Information Cards */

.info-card {
    background-color: #1A2230;
    border: 1px solid #344258;
    border-radius: 12px;
    padding: 20px;
    min-height: 145px;
    margin-bottom: 15px;
}

.info-card h3 {
    color: #FFFFFF;
    font-size: 18px;
    margin-bottom: 10px;
}

.info-card p {
    color: #B8C4D5;
    font-size: 14px;
    line-height: 1.7;
}

/* Prediction Score */

.score-card {
    background: linear-gradient(135deg, #172B46, #1A2638);
    border: 1px solid #3B5878;
    border-radius: 18px;
    padding: 32px;
    text-align: center;
    margin-top: 15px;
    margin-bottom: 20px;
}

.score-label {
    color: #B8C4D5;
    font-size: 16px;
    font-weight: 600;
}

.score-number {
    color: #60A5FA;
    font-size: clamp(45px, 7vw, 66px);
    font-weight: 800;
    margin: 10px 0;
}

.score-description {
    color: #C5D1E0;
    font-size: 14px;
}

/* Workflow */

.workflow-number {
    color: #60A5FA;
    font-size: 24px;
    font-weight: 750;
}

.workflow-title {
    color: #FFFFFF;
    font-size: 16px;
    font-weight: 700;
}

.workflow-text {
    color: #AAB4C3;
    font-size: 13px;
    line-height: 1.6;
}

/* Navigation */

.stRadio > div {
    gap: 12px;
    flex-wrap: wrap;
}

.stRadio > div > label {
    background-color: #202938;
    border: 1px solid #344258;
    border-radius: 9px;
    padding: 9px 20px;
}

.stRadio > div > label p {
    color: #F5F7FA !important;
    font-size: 15px !important;
    font-weight: 600 !important;
}

.stRadio > div > label[data-checked="true"] {
    background-color: #1D4ED8;
    border-color: #3B82F6;
}

/* Input Fields */

[data-testid="stWidgetLabel"] p {
    color: #F5F7FA !important;
    font-weight: 600;
}

[data-testid="stNumberInput"] input {
    background-color: #202938 !important;
    color: #FFFFFF !important;
}

[data-testid="stSelectbox"] div[data-baseweb="select"] {
    background-color: #202938 !important;
    color: #FFFFFF !important;
}

[data-testid="stSelectbox"] div[data-baseweb="select"] * {
    color: #FFFFFF !important;
}

/* Submit Button */

div.stFormSubmitButton > button {
    background-color: #2563EB;
    color: white;
    border: none;
    border-radius: 9px;
    min-height: 48px;
    font-size: 16px;
    font-weight: 650;
}

div.stFormSubmitButton > button:hover {
    background-color: #1D4ED8;
    color: white;
}

/* Metrics */

[data-testid="stMetric"] {
    background-color: #1C2330;
    border: 1px solid #344258;
    padding: 18px;
    border-radius: 12px;
}

[data-testid="stMetricLabel"] {
    color: #B8C4D5 !important;
}

[data-testid="stMetricValue"] {
    color: #60A5FA !important;
    font-weight: 750 !important;
}

/* Footer */

.footer-line {
    border-top: 1px solid #344258;
    margin-top: 30px;
}

.footer {
    color: #8995A5;
    text-align: center;
    padding: 20px;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)


# 4. Application Header

st.markdown(
    '<h1 class="main-heading">Student Mental Health Score Prediction</h1>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-heading">Explore student lifestyle patterns through Machine Learning</div>',
    unsafe_allow_html=True
)

st.write("")


# 5. Navigation

page = st.radio(
    "Navigation",
    ["Home", "Prediction", "About Project"],
    horizontal=True,
    label_visibility="collapsed",
    key="main_navigation"
)

st.divider()


# 6. Home Page

if page == "Home":

    st.markdown("""
    <div class="hero-card">
        <div class="hero-title">
            Exploring the Factors Behind Student Well-being
        </div>
        <div class="hero-text">
            Student well-being is influenced by different parts of everyday
            life. Academic responsibilities, social media habits, sleep,
            physical activity and stress are some of the factors that can
            be explored together to understand student lifestyle patterns.
            <br><br>
            This project uses a Machine Learning regression model to estimate
            a student's Mental Health Score from the information provided.
            It brings personal, academic, digital and lifestyle factors
            together in one simple application.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-heading">Project at a Glance</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Dataset Records", "5,000")
        st.caption("Records in the project dataset")

    with col2:
        st.metric("Dataset Columns", "13")
        st.caption("Available dataset attributes")

    with col3:
        st.metric("Problem Type", "Regression")
        st.caption("Prediction of a numerical score")

    st.divider()

    st.markdown(
        '<div class="section-heading">Why Explore Student Well-being?</div>',
        unsafe_allow_html=True
    )

    st.write("""
    Student life involves balancing education, personal responsibilities
    and digital activities. Looking at these factors together can help
    explore patterns in student routines and the score recorded in the
    project dataset.
    """)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="info-card">
            <h3>Academic Routine</h3>
            <p>
                Study hours and academic level provide information
                about a student's educational routine.
            </p>
        </div>

        <div class="info-card">
            <h3>Digital Activities</h3>
            <p>
                Daily social media usage, phone unlocks and preferred
                platforms help describe digital habits.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="info-card">
            <h3>Daily Lifestyle</h3>
            <p>
                Sleep duration and physical activity are included
                to represent everyday lifestyle habits.
            </p>
        </div>

        <div class="info-card">
            <h3>Personal Factors</h3>
            <p>
                Age, gender, country and reported stress level
                are also considered by the model.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    st.markdown(
        '<div class="section-heading">What Can You Do With This Application?</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="info-card">
            <h3>01. Enter Information</h3>
            <p>
                Provide personal, academic, social media and
                lifestyle details through the prediction form.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="info-card">
            <h3>02. Generate Prediction</h3>
            <p>
                The trained regression pipeline processes the
                submitted information and returns an estimated score.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="info-card">
            <h3>03. View Your Result</h3>
            <p>
                Review the predicted score, submitted information
                and download a report of the result.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    st.info(
        "Visit the Prediction page to enter information and generate "
        "a Mental Health Score estimate."
    )


# 7. Prediction Page

elif page == "Prediction":

    st.markdown(
        '<div class="section-heading">Generate a Mental Health Score</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Enter the student's information below. All values will be "
        "sent to the prediction API."
    )

    country_options = [
        "India",
        "USA",
        "Canada",
        "Australia",
        "UK",
        "Germany",
        "Mexico",
        "Turkey",
        "France",
        "Other"
    ]

    platform_options = [
        "Facebook",
        "LinkedIn",
        "Instagram",
        "Snapchat",
        "Twitter",
        "YouTube",
        "TikTok",
        "LINE",
        "KakaoTalk",
        "VKontakte",
        "WhatsApp",
        "WeChat"
    ]

    # Prediction Form

    with st.form("prediction_form"):

        st.markdown("### Personal and Academic Information")

        col1, col2, col3 = st.columns(3)

        with col1:

            age = st.number_input(
                "Age",
                min_value=10,
                max_value=100,
                value=20
            )

            gender = st.selectbox(
                "Gender",
                ["Male", "Female"]
            )

            country = st.selectbox(
                "Country",
                country_options
            )

        with col2:

            academic_level = st.selectbox(
                "Academic Level",
                ["Undergraduate", "Graduate", "High School"]
            )

            stress_level = st.selectbox(
                "Stress Level",
                ["Low", "Medium", "High", "Very High"]
            )

        with col3:

            purpose = st.selectbox(
                "Purpose of Use",
                ["Networking", "Education", "Entertainment", "News"]
            )

            platform = st.selectbox(
                "Most Used Platform",
                platform_options
            )

        st.divider()

        st.markdown("### Social Media and Lifestyle Information")

        col1, col2, col3 = st.columns(3)

        with col1:

            usage_hours = st.number_input(
                "Average Daily Usage Hours",
                min_value=0.0,
                max_value=24.0,
                value=4.0,
                step=0.5
            )

            daily_unlocks = st.number_input(
                "Daily Unlocks",
                min_value=0,
                max_value=10000,
                value=50
            )

        with col2:

            study_hours = st.number_input(
                "Study Hours",
                min_value=0.0,
                max_value=24.0,
                value=3.0,
                step=0.5
            )

            physical_activity = st.number_input(
                "Physical Activity Hours",
                min_value=0.0,
                max_value=24.0,
                value=1.0,
                step=0.5
            )

        with col3:

            sleep_hours = st.number_input(
                "Sleep Hours Per Night",
                min_value=0.0,
                max_value=24.0,
                value=7.0,
                step=0.5
            )

        st.write("")

        submit = st.form_submit_button(
            "Generate Prediction",
            use_container_width=True
        )

    # Send Input Data to FastAPI

    if submit:

        input_data = {
            "Age": age,
            "Gender": gender,
            "Country": country,
            "Academic_Level": academic_level,
            "Most_Used_Platform": platform,
            "Purpose_Of_Use": purpose,
            "Avg_Daily_Usage_Hours": usage_hours,
            "Daily_Unlocks": daily_unlocks,
            "Study_Hours": study_hours,
            "Physical_Activity_Hours": physical_activity,
            "Sleep_Hours_Per_Night": sleep_hours,
            "Stress_Level": stress_level
        }

        st.session_state.prediction = None
        st.session_state.input_data = None

        try:

            with st.spinner("Generating your prediction..."):

                response = requests.post(
                    API_URL,
                    json=input_data,
                    timeout=60
                )

            if response.status_code == 200:

                result = response.json()

                if "predicted_mental_health_score" not in result:

                    st.error(
                        "The API response does not contain "
                        "'predicted_mental_health_score'. "
                        "Please check your FastAPI response."
                    )

                else:

                    score = float(
                        result["predicted_mental_health_score"]
                    )

                    if not math.isfinite(score):

                        st.error("The API returned an invalid score.")

                    else:

                        st.session_state.prediction = score
                        st.session_state.input_data = input_data

            else:

                st.error(
                    f"Prediction failed. API status code: "
                    f"{response.status_code}"
                )

                try:
                    st.json(response.json())

                except ValueError:
                    st.code(response.text)

        except requests.exceptions.ConnectionError:

            st.error(
                "Cannot connect to FastAPI. Start your backend "
                "and check the API URL."
            )

        except requests.exceptions.Timeout:

            st.error(
                "The request timed out. Please try again."
            )

        except (ValueError, TypeError):

            st.error(
                "Invalid prediction response received from the API."
            )

        except requests.exceptions.RequestException as e:

            st.error(f"API request error: {e}")

        except Exception as e:

            st.error(f"Unexpected error: {e}")

    # Display Prediction Result

    if st.session_state.prediction is not None:

        score = st.session_state.prediction
        input_data = st.session_state.input_data

        st.divider()

        st.markdown(
            '<div class="section-heading">Prediction Result</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            f"""
            <div class="score-card">
                <div class="score-label">
                    PREDICTED MENTAL HEALTH SCORE
                </div>
                <div class="score-number">{score:.2f}</div>
                <div class="score-description">
                    Numerical estimate generated by the trained model
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        # Score Visualization

        st.markdown("### Score Visualization")

        progress = (score - 3) / 7
        progress = max(0.0, min(1.0, progress))

        st.progress(progress)

        col1, col2, col3 = st.columns(3)

        with col1:
            st.caption("3.00 | Lower end")

        with col2:
            st.caption("6.50 | Midpoint")

        with col3:
            st.caption("10.00 | Upper end")

        st.caption(
            "The bar shows the position of the predicted value "
            "on the 3 to 10 reference scale. It does not represent "
            "a clinical assessment."
        )

        st.divider()

        # Display Submitted Information

        st.markdown("### Submitted Information")

        col1, col2, col3 = st.columns(3)

        with col1:

            st.markdown("#### Personal Information")

            st.write("**Age:**", input_data["Age"])
            st.write("**Gender:**", input_data["Gender"])
            st.write("**Country:**", input_data["Country"])

            st.write(
                "**Academic Level:**",
                input_data["Academic_Level"]
            )

        with col2:

            st.markdown("#### Social Media Information")

            st.write(
                "**Platform:**",
                input_data["Most_Used_Platform"]
            )

            st.write(
                "**Purpose:**",
                input_data["Purpose_Of_Use"]
            )

            st.write(
                "**Daily Usage:**",
                input_data["Avg_Daily_Usage_Hours"],
                "hours"
            )

            st.write(
                "**Daily Unlocks:**",
                input_data["Daily_Unlocks"]
            )

        with col3:

            st.markdown("#### Lifestyle Information")

            st.write(
                "**Study Hours:**",
                input_data["Study_Hours"],
                "hours"
            )

            st.write(
                "**Physical Activity:**",
                input_data["Physical_Activity_Hours"],
                "hours"
            )

            st.write(
                "**Sleep Hours:**",
                input_data["Sleep_Hours_Per_Night"],
                "hours"
            )

            st.write(
                "**Stress Level:**",
                input_data["Stress_Level"]
            )

        st.divider()

        # Download Prediction Report

        st.markdown("### Download Prediction Report")

        report = {
            "project": "Student Mental Health Score Prediction",
            "model": "Random Forest Regressor",
            "input_data": input_data,
            "predicted_mental_health_score": score,
            "reference_scale": {
                "minimum": 3,
                "maximum": 10
            },
            "note": (
                "This is a machine learning estimate, "
                "not a clinical diagnosis."
            )
        }

        st.download_button(
            label="Download Prediction Report",
            data=json.dumps(report, indent=4),
            file_name="student_mental_health_report.json",
            mime="application/json",
            use_container_width=True
        )

        st.caption(
            "This prediction is an estimate based on patterns in the "
            "training dataset. It is not a medical diagnosis."
        )


# 8. About Project Page

elif page == "About Project":

    st.markdown(
        '<div class="section-heading">About the Project</div>',
        unsafe_allow_html=True
    )

    st.write("""
    Student Mental Health Score Prediction is a Machine Learning
    regression project that explores the relationship between
    student lifestyle information, academic routines and social
    media activities.

    The application accepts user information, processes it through
    a trained Machine Learning pipeline and displays an estimated
    Mental Health Score.
    """)

    st.divider()

    # Project Objective

    st.markdown("### Project Objective")

    st.write("""
    The main objective is to develop a regression-based prediction
    system that uses multiple student-related features to estimate
    the numerical target variable, Mental_Health_Score.

    The project also demonstrates how a trained Machine Learning
    model can be integrated into a working application using
    Streamlit and FastAPI.
    """)

    st.divider()

    # Dataset Information

    st.markdown("### Dataset Information")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Records", "5,000")

    with col2:
        st.metric("Total Columns", "13")

    with col3:
        st.metric("Target Variable", "Mental Health Score")

    st.write(
        "**Dataset:** Student Social Media And Mental Health Impact"
    )

    st.write("**Target column:** `Mental_Health_Score`")

    st.write("**Machine Learning task:** Regression")

    st.divider()

    # Features Used

    st.markdown("### Features Used in the Project")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("#### Numerical Features")

        st.write("""
        - Age
        - Average Daily Usage Hours
        - Daily Unlocks
        - Study Hours
        - Physical Activity Hours
        - Sleep Hours Per Night
        """)

    with col2:

        st.markdown("#### Categorical Features")

        st.write("""
        - Gender
        - Country
        - Academic Level
        - Most Used Platform
        - Purpose of Use
        - Stress Level
        """)

    st.divider()

    # Machine Learning Workflow

    st.markdown("### Machine Learning Workflow")

    st.write(
        "The model development process follows these main stages:"
    )

    workflow = [
        (
            "01",
            "Data Collection",
            "Load the student social media and mental health dataset."
        ),
        (
            "02",
            "Data Understanding",
            "Inspect columns, data types, unique values and target distribution."
        ),
        (
            "03",
            "Data Cleaning",
            "Handle duplicate records and prepare values for analysis."
        ),
        (
            "04",
            "Exploratory Data Analysis",
            "Study feature distributions, patterns and relationships."
        ),
        (
            "05",
            "Feature Engineering",
            "Prepare useful features and group less frequent country values."
        ),
        (
            "06",
            "Data Preprocessing",
            "Use transformations, scaling and encoding for different feature types."
        ),
        (
            "07",
            "Model Training",
            "Train a Random Forest Regressor using the prepared dataset."
        ),
        (
            "08",
            "Model Evaluation",
            "Evaluate model performance using regression evaluation metrics."
        ),
        (
            "09",
            "Pipeline and Tuning",
            "Combine preprocessing and modelling, then tune model parameters."
        ),
        (
            "10",
            "Model Saving",
            "Save the trained pipeline using Joblib for later use."
        ),
        (
            "11",
            "Application Development",
            "Connect the saved model to FastAPI and build the Streamlit interface."
        )
    ]

    for number, title, description in workflow:

        st.markdown(
            f"""
            <div class="info-card">
                <div class="workflow-number">{number}</div>
                <div class="workflow-title">{title}</div>
                <div class="workflow-text">{description}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.divider()

    # Model Development

    st.markdown("### Model Development")

    st.write("""
    A Random Forest Regressor is used to estimate the target
    variable. The model is integrated with a preprocessing
    pipeline so that incoming user data receives the same
    transformations used during model training.
    """)

    st.markdown("#### Preprocessing Techniques")

    st.write("""
    - Log transformation for Study_Hours
    - StandardScaler for numerical features
    - Ordinal encoding for Stress_Level
    - OneHotEncoder for nominal categorical features
    - ColumnTransformer to organize feature preprocessing
    - Pipeline to combine preprocessing and model training
    """)

    st.markdown("#### Model Evaluation")

    st.write("""
    Regression models can be evaluated using:

    - Mean Absolute Error (MAE)
    - Mean Squared Error (MSE)
    - Root Mean Squared Error (RMSE)
    - R-squared (R²)
    """)

    st.divider()

    # Application Architecture

    st.markdown("### Application Architecture")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div class="info-card">
            <h3>Streamlit</h3>
            <p>
                Provides the Home, Prediction and About Project pages.
            </p>
        </div>

        <div class="info-card">
            <h3>FastAPI</h3>
            <p>
                Receives input data and returns the model prediction.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown("""
        <div class="info-card">
            <h3>Scikit-learn</h3>
            <p>
                Provides preprocessing tools and the Random Forest model.
            </p>
        </div>

        <div class="info-card">
            <h3>Joblib</h3>
            <p>
                Stores and loads the trained Machine Learning pipeline.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    # Project Limitations

    st.markdown("### Project Limitations")

    st.write("""
    - Predictions depend on the quality and coverage of the training dataset.
    - The model only learns patterns represented in the available data.
    - Predictions may vary for inputs that differ from the training data.
    - The predicted score is not a clinical or medical assessment.
    """)

    st.divider()

    # Technologies Used

    st.markdown("### Technologies Used")

    st.write(
        "Python | Pandas | NumPy | Scikit-learn | Joblib | "
        "Streamlit | FastAPI | Uvicorn | Requests"
    )


# 9. Application Footer

st.markdown(
    '<div class="footer-line"></div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="footer">Student Mental Health Score Prediction | Machine Learning Project</div>',
    unsafe_allow_html=True
)
