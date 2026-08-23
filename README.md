# Global Cancer Intelligence System

## OncoVision AI — Cancer Data Analytics & Severity Prediction Platform

An end-to-end **Data Science and Machine Learning project** that analyzes global cancer patient data, explores important risk factors, performs statistical and exploratory analysis, and provides an interactive AI-powered application for cancer severity prediction.

The project began with raw cancer patient data and progressed through:

**Data Understanding → Exploratory Data Analysis → Statistical Analysis → Risk Factor Analysis → Machine Learning → Model Evaluation → Interactive Application**

The final result is **OncoVision AI**, an interactive Streamlit application that allows users to explore cancer-related insights and generate a predicted cancer severity score based on selected risk factors.

---

## Live Application

🚀 **[Open OncoVision AI](https://oncovision-ai.streamlit.app)**

Explore the interactive cancer analytics dashboard and AI-powered severity prediction system.

---

# Table of Contents

- [Project Overview](#project-overview)
- [Project Objectives](#project-objectives)
- [Dataset Information](#dataset-information)
- [Complete Project Workflow](#complete-project-workflow)
- [Data Understanding and Analysis](#data-understanding-and-analysis)
- [Exploratory Data Analysis](#exploratory-data-analysis)
- [Statistical Analysis](#statistical-analysis)
- [Risk Factor Analysis](#risk-factor-analysis)
- [Machine Learning Development](#machine-learning-development)
- [Model Results](#model-results)
- [OncoVision AI Application](#oncovision-ai-application)
- [AI Prediction Workflow](#ai-prediction-workflow)
- [Technologies Used](#technologies-used)
- [Project Structure](#project-structure)
- [Installation and Usage](#installation-and-usage)
- [Project Visualizations](#project-visualizations)
- [Key Insights](#key-insights)
- [Future Improvements](#future-improvements)
- [Disclaimer](#disclaimer)
- [Author](#author)

---

# Project Overview

The **Global Cancer Intelligence System** is a Data Science and Machine Learning project developed to analyze cancer-related patient data and transform it into meaningful analytical and predictive insights.

The dataset contains information related to:

- Patient demographics
- Cancer types and stages
- Geographic distribution
- Smoking
- Alcohol use
- Air pollution
- Obesity level
- Genetic risk
- Treatment cost
- Survival years
- Cancer severity

The project explores relationships between these variables using **Exploratory Data Analysis (EDA)**, **statistical analysis**, **data visualization**, and **machine learning**.

After completing the analytical and machine learning stages, the work was integrated into an interactive web application called **OncoVision AI**.

---

# Project Objectives

The main objectives of this project are:

- Analyze global cancer patient data.
- Understand the structure and characteristics of the dataset.
- Explore patterns related to cancer types and cancer stages.
- Analyze patient age and geographic distribution.
- Study lifestyle, environmental, and genetic risk factors.
- Explore relationships between risk factors and cancer severity.
- Perform statistical testing to investigate important findings.
- Build machine learning models for cancer severity prediction.
- Evaluate model performance.
- Develop an interactive application for data exploration and prediction.
- Present analytical insights in a clear and understandable format.

---

# Dataset Information

The project uses a global cancer patient dataset covering the period from **2015 to 2024**.

## Dataset Summary

| Property | Details |
|---|---|
| Total Records | 50,000+ |
| Total Features | 15 |
| Time Period | 2015–2024 |
| Coverage | Global countries and regions |
| Target Variable | Target Severity Score |

## Dataset Features

The dataset includes the following information:

- `Patient_ID`
- `Age`
- `Gender`
- `Country_Region`
- `Year`
- `Genetic_Risk`
- `Air_Pollution`
- `Alcohol_Use`
- `Smoking`
- `Obesity_Level`
- `Cancer_Type`
- `Cancer_Stage`
- `Treatment_Cost_USD`
- `Survival_Years`
- `Target_Severity_Score`

These features provide information about demographic, geographic, lifestyle, environmental, genetic, clinical, treatment, and survival-related factors.

---

# Complete Project Workflow

The project follows an end-to-end Data Science workflow:

```text
Raw Cancer Dataset
        │
        ▼
Data Understanding
        │
        ▼
Data Exploration and Preparation
        │
        ▼
Exploratory Data Analysis
        │
        ▼
Statistical Analysis
        │
        ▼
Risk Factor and Feature Analysis
        │
        ▼
Feature Selection
        │
        ▼
Machine Learning Model Development
        │
        ▼
Model Evaluation
        │
        ▼
Model Saving
        │
        ▼
OncoVision AI Application
        │
        ▼
Interactive Analytics and AI Prediction
```

---

# Data Understanding and Analysis

The project started by exploring the structure of the cancer dataset.

The analysis included:

- Understanding the number of records and features.
- Examining column names and data types.
- Reviewing numerical and categorical variables.
- Exploring descriptive statistics.
- Understanding the distribution of important features.
- Identifying variables useful for visualization and machine learning.

The dataset contains both numerical and categorical information, allowing the project to explore multiple aspects of cancer-related patient data.

---

# Exploratory Data Analysis

Exploratory Data Analysis was performed to understand patterns and relationships within the dataset.

The analysis included visual exploration of:

## Cancer Type Distribution

The distribution of different cancer types was analyzed to understand how patient records are distributed across cancer categories.

## Cancer Stage Distribution

Cancer stages were analyzed to understand the distribution of patients across different stages.

## Patient Age Distribution

Patient age patterns were explored to understand the age distribution present in the dataset.

## Geographic Analysis

Country and region-based information was analyzed to explore the distribution of patient records across different locations.

## Survival Analysis

Survival years were analyzed to explore patterns across cancer types and patient groups.

## Treatment Analysis

Treatment cost information was explored as part of the overall analytical workflow.

---

# Statistical Analysis

Statistical testing was also included in the project to investigate the relationship between smoking and cancer severity.

A **T-test** was conducted to evaluate the impact of smoking on cancer severity.

## Statistical Results

| Metric | Result |
|---|---:|
| T-Statistic | 3.49 |
| P-Value | 0.00051 |

The statistical analysis indicated a statistically significant relationship between smoking and cancer severity within the analyzed dataset.

This analysis was used as part of the broader investigation of cancer-related risk factors.

---

# Risk Factor Analysis

The project analyzes major lifestyle, environmental, and genetic factors associated with the dataset.

The main factors explored include:

## Smoking

Smoking was analyzed as an important lifestyle-related factor.

The analysis included examining its relationship with cancer severity and identifying its importance within the machine learning workflow.

## Alcohol Use

Alcohol use was explored as another lifestyle-related variable.

## Air Pollution

Air pollution was analyzed as an environmental factor included in the cancer dataset.

## Genetic Risk

Genetic risk was explored as a potential contributing factor to the target severity score.

## Obesity Level

Obesity level was included in the risk factor analysis and prediction workflow.

These factors later became an important part of the AI prediction interface.

---

# Feature Analysis

Feature analysis was performed to understand which variables contributed to cancer severity prediction.

The project includes feature importance analysis to identify influential factors within the machine learning workflow.

One important finding from the original analysis was that:

> **Smoking was identified as a strong predictor of cancer severity in the analyzed model.**

The project also includes visual analysis of other factors such as:

- Genetic Risk
- Air Pollution
- Alcohol Use
- Obesity Level

---

# Machine Learning Development

After completing the data analysis stage, machine learning techniques were used to predict the **Target Severity Score**.

The general machine learning workflow included:

```text
Feature Selection
        │
        ▼
Train-Test Split
        │
        ▼
Model Training
        │
        ▼
Model Evaluation
        │
        ▼
Model Saving
        │
        ▼
Application Integration
```

The project experimented with machine learning models during development.

The original project analysis achieved its strongest reported result using a:

**Random Forest Regressor**

The final interactive prediction workflow was integrated with a trained regression model for predicting the cancer severity score.

---

# Prediction Features

The AI prediction system uses five major input features:

```text
Genetic Risk
Air Pollution
Alcohol Use
Smoking
Obesity Level
```

These values are entered by the user on a scale from **0 to 10**.

The application also provides indicators to help users understand the approximate meaning of the entered values.

For example:

| Score Range | General Indicator |
|---|---|
| 0–3 | Low |
| 4–7 | Moderate |
| 8–10 | High |

The exact interpretation depends on the individual risk factor and is used only to make the interface easier to understand.

---

# Model Results

The original machine learning analysis reported the following results:

| Metric | Result |
|---|---:|
| Algorithm | Random Forest Regressor |
| R² Score | 0.767 |
| Mean Absolute Error | 0.49 |

These results indicate that the model was able to capture a substantial portion of the variation in the target severity score within the analyzed dataset.

---

# OncoVision AI Application

**OncoVision AI** is the interactive web application developed as the final implementation of the Global Cancer Intelligence System.

It transforms the Data Science and Machine Learning work into a user-friendly platform.

The application is built using **Streamlit** and provides multiple sections for data exploration and prediction.

---

## Application Pages

### 1. Overview

The Overview page provides a high-level summary of the dataset.

It includes:

- Total Patients
- Average Age
- Average Survival
- Average Treatment Cost
- Cancer Type Distribution
- Cancer Stage Distribution
- Top Countries by Patient Records
- Average Survival by Cancer Type

---

### 2. Analytics

The Analytics page provides a more detailed view of the dataset.

It explores:

- Patient Age Distribution
- Survival Patterns
- Cancer Type Analysis
- Treatment-related insights
- Additional analytical patterns

Interactive visualizations allow users to explore the data more clearly.

---

### 3. Risk Factors

The Risk Factors page focuses on the major variables used in the risk analysis.

It includes:

- Average Smoking Level
- Average Alcohol Use
- Average Genetic Risk
- Average Risk Factor Levels
- Obesity Level Distribution

This section provides a focused view of lifestyle, environmental, and genetic factors present in the dataset.

---

### 4. AI Prediction

The AI Prediction page allows users to enter values for:

- Genetic Risk
- Air Pollution
- Alcohol Use
- Smoking
- Obesity Level

The trained machine learning model processes these inputs and generates a:

**Predicted Cancer Severity Score**

The result is displayed on a scale of:

```text
0 ─────────────────────── 10
```

The application also provides:

- Severity interpretation
- Low, Moderate, or High indication
- General health guidance
- General precautionary suggestions

---

### 5. About

The About page explains:

- The purpose of OncoVision AI
- Project mission
- Platform features
- Application workflow
- Technologies used
- Data Science workflow
- Project disclaimer

---

# AI Prediction Workflow

The prediction process follows this flow:

```text
User Input
    │
    ▼
Risk Factor Values
    │
    ▼
Machine Learning Model
    │
    ▼
Predicted Cancer Severity Score
    │
    ▼
Severity Interpretation
    │
    ▼
General Health Guidance
```

The AI prediction feature was designed to make the trained machine learning model easier to interact with through a simple web interface.

---

# Technologies Used

| Technology | Usage |
|---|---|
| Python | Core programming language used throughout the project |
| Pandas | Data loading, processing, manipulation, and analysis |
| NumPy | Numerical operations and data handling |
| Matplotlib | Data visualization during exploratory analysis |
| Seaborn | Statistical and analytical visualizations |
| Scikit-learn | Machine learning development and evaluation |
| Random Forest Regressor | Original regression model used in the reported ML results |
| Regression Model | Integrated into the final prediction workflow |
| Plotly | Interactive charts and visualizations in the application |
| Streamlit | Development of the interactive web application |
| HTML | Custom structure for interface components |
| CSS | Styling, colors, typography, cards, spacing, and layout |
| Jupyter Notebook | Data analysis and machine learning experimentation |
| VS Code | Application development |
| Git | Version control |
| GitHub | Project hosting and version management |
| venv | Python dependency isolation |

---

# Project Structure

```text
Global_Cancer_Intelligence_System/
│
├── app/
│   └── app.py
│
├── data/
│   └── cancer dataset
│
├── docs/
│
├── models/
│   └── trained machine learning model
│
├── notebooks/
│   └── data analysis and machine learning notebooks
│
├── reports/
│   └── Global_Cancer_Intelligence_System_Report.pdf
│
├── visuals/
│   └── project visualizations and screenshots
│
├── README.md
│
└── .gitignore
```

> The `venv` folder is intentionally excluded from the repository using `.gitignore`.

---

# Installation and Usage

## 1. Clone the Repository

```bash
git clone <repository-url>
```

## 2. Navigate to the Project Folder

```bash
cd Global_Cancer_Intelligence_System
```

## 3. Create a Virtual Environment

```bash
python -m venv venv
```

## 4. Activate the Virtual Environment

### Windows PowerShell

```powershell
venv\Scripts\Activate.ps1
```

### Windows Command Prompt

```cmd
venv\Scripts\activate
```

## 5. Install Required Libraries

```bash
pip install pandas numpy scikit-learn plotly streamlit matplotlib seaborn
```

## 6. Run the Application

```bash
streamlit run app/app.py
```

The OncoVision AI application will then open in your browser.

---

# Project Visualizations

The project includes multiple visualizations generated during the Data Analysis stage.

## Age Distribution

![Age Distribution](visuals/age_distribution.png)

## Top Risk Factors Affecting Cancer Severity

![Feature Importance](visuals/top_risk_factors_dashboard.png)

## Country-wise Cancer Severity

![Country Dashboard](visuals/country_dashboard_premium.png)

## Smoking Impact on Cancer Severity

![Smoking Severity](visuals/smoking_severity_clean.png)

## Genetic Risk Analysis

![Genetic Risk](visuals/genetic_risk_clean.png)

## Air Pollution Analysis

![Air Pollution](visuals/air_pollution_clean.png)

## Lifestyle Dashboard

![Lifestyle Dashboard](visuals/lifestyle_dashboard.png)

---

# Key Insights

Some of the major findings and outcomes from the project include:

- The dataset contains more than 50,000 cancer patient records.
- Multiple demographic, lifestyle, environmental, genetic, and clinical variables were analyzed.
- Cancer types and stages were explored using interactive visualizations.
- Patient age, geographic distribution, survival patterns, and treatment-related information were analyzed.
- Smoking was identified as an important predictor in the original feature analysis.
- Statistical testing indicated a statistically significant relationship between smoking and cancer severity within the analyzed dataset.
- Machine learning was successfully used to predict the Target Severity Score.
- The final analytical and predictive workflow was transformed into the interactive OncoVision AI application.

---

# Future Improvements

The project can be extended in several ways:

- Integrate larger and validated real-world datasets.
- Compare multiple machine learning models.
- Improve model explainability.
- Add additional patient and clinical features.
- Add user authentication.
- Integrate a database for data storage.
- Add automated report generation.
- Deploy the application on a cloud platform.
- Add advanced filtering and dashboard functionality.
- Add explainable AI techniques for prediction interpretation.

Any future clinical implementation would require appropriate medical validation, privacy protection, domain expertise, and regulatory considerations.

---

# Disclaimer

This project is developed for **educational, analytical, and portfolio purposes**.

The predictions and insights generated by the Global Cancer Intelligence System and OncoVision AI are based on the available dataset and trained machine learning models.

**The application is not a medical diagnostic system.**

The results must not be used as a replacement for:

- Professional medical advice
- Clinical diagnosis
- Medical treatment
- Healthcare services

Users should always consult qualified healthcare professionals for medical concerns.

---

# Author

**Samadhan Sathe**

Data Science and Machine Learning Project

---

## Project Summary

```text
Global Cancer Dataset
        ↓
Data Understanding
        ↓
Exploratory Data Analysis
        ↓
Statistical Analysis
        ↓
Risk Factor Analysis
        ↓
Feature Analysis
        ↓
Machine Learning
        ↓
Model Evaluation
        ↓
OncoVision AI
        ↓
Interactive Analytics and AI Prediction
```

**Global Cancer Intelligence System** demonstrates the complete journey of transforming a raw healthcare dataset into an interactive **Data Science and Machine Learning application**.