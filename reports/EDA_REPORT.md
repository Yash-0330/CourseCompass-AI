
# Exploratory Data Analysis Report

## Project: Online Course Recommendation System

**Project ID:** P727  
**Milestone:** 30 November 2026  
**Project Phase:** Exploratory Data Analysis

---

## 1. Introduction

This project aims to develop an Online Course Recommendation System that can suggest relevant courses based on learner interests, course attributes, enrollment information, engagement patterns, and ratings.

Exploratory Data Analysis (EDA) is performed to understand the dataset, identify data quality issues, study learner behavior, and discover patterns that may be useful for developing the recommendation system.

## 2. EDA Objectives

The main objectives are:

1. Understand the dataset structure.
2. Identify missing values and duplicate records.
3. Analyze course ratings and difficulty levels.
4. Examine course popularity, price, and duration.
5. Analyze learner engagement and previous course experience.
6. Study certification and study material availability.
7. Investigate feedback scores and feature correlations.
8. Identify data quality limitations.
9. Summarize findings relevant to course recommendations.


## 3. Dataset Description

The dataset contains information about online courses, learners, ratings, enrollment-related attributes, and engagement.

### Dataset Overview

| Metric | Value |
|---|---|
| Total Records | [Actual Value] |
| Total Columns | [Actual Value] |
| Unique Learners | [Actual Value] |
| Unique Course IDs | [Actual Value] |
| Unique Course Topics | [Actual Value] |

### Dataset Features

| Feature | Description |
|---|---|
| user_id | Learner identifier |
| course_id | Course identifier |
| course_name | Course topic or name |
| instructor | Instructor information |
| course_duration_hours | Course duration in hours |
| certification_offered | Certification availability |
| difficulty_level | Course difficulty level |
| rating | Recorded course rating |
| enrollment_numbers | Enrollment-related count |
| course_price | Course price |
| feedback_score | Recorded feedback score |
| study_material_available | Study material availability |
| time_spent_hours | Recorded study time |
| previous_courses_taken | Previous course experience |



## 4. EDA Methodology

### Tools and Libraries

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook

### Analysis Performed

1. Dataset structure and data quality checks
2. Univariate analysis of numerical and categorical features
3. Course price and duration analysis
4. Learner engagement analysis
5. Certification and study material comparisons
6. Feedback and rating analysis
7. Correlation analysis
8. User behavior and course topic analysis

### Data Quality Approach

Missing values, exact duplicates, repeated learner-course combinations, numerical validity, and course identifier consistency were investigated.

Potential issues were documented without automatically deleting or modifying records.



## 5. Exploratory Data Analysis Findings

### 5.1 Rating Distribution

![Rating Distribution](../visualizations/rating_distribution.png)

**Finding:** [Enter actual rating statistics and observations]

### 5.2 Difficulty Level Distribution

![Difficulty Distribution](../visualizations/difficulty_distribution.png)

**Finding:** [Enter difficulty level percentages]

### 5.3 Top 10 Course Topics

![Top Course Topics](../visualizations/top_10_courses.png)

**Finding:** [Enter most frequently represented topics]

### 5.4 Course Price Analysis

![Price Distribution](../visualizations/course_price_distribution.png)

**Finding:** [Enter average price, range, and outlier observations]

### 5.5 Course Duration Analysis

![Duration Analysis](../visualizations/duration_vs_difficulty.png)

**Finding:** [Enter average duration and difficulty comparison]

### 5.6 Learner Engagement

![Learner Engagement](../visualizations/learner_engagement.png)

**Finding:** [Enter study time and previous course observations]

### 5.7 Certification Analysis

![Certification](../visualizations/certification_distribution.png)

**Finding:** [Enter certification distribution and rating comparison]

### 5.8 Study Material Analysis

![Study Materials](../visualizations/study_material_distribution.png)

**Finding:** [Enter availability and engagement observations]

### 5.9 Feedback Analysis

![Feedback Distribution](../visualizations/feedback_distribution.png)

**Finding:** [Enter feedback statistics and rating relationship]

### 5.10 Correlation Analysis

![Correlation Heatmap](../visualizations/correlation_heatmap.png)

**Finding:** [Enter strongest positive and negative correlations]

### 5.11 User Behavior Analysis

![User Activity](../visualizations/user_activity_distribution.png)

![Unique Learners by Topic](../visualizations/top_topics_unique_learners.png)

**Finding:** [Enter activity statistics and top topics by unique learners]



## 6. Data Quality Findings

### 6.1 Missing Values

Total missing values: [Actual Value]

Observation: [Describe results]

### 6.2 Duplicate Records

Exact duplicate records: [Actual Value]

Repeated learner-course ID pairs: [Actual Value]

Repeated learner-topic pairs: [Actual Value]

### 6.3 Course Identifier Consistency

Course IDs associated with multiple course names: [Actual Value]

This is a critical issue because the recommendation system requires reliable identification of course offerings.

### 6.4 Numerical and Categorical Validity

[Document negative values, unexpected ranges, or inconsistent category labels found during validation.]

### 6.5 Data Limitations

- Course identifiers may not uniquely identify course offerings.
- Repeated learner-topic records do not necessarily represent errors.
- Record frequency should not automatically be interpreted as confirmed enrollments.
- Correlation does not establish causation.
- Recorded course attributes require validation before course-level modeling.



## 7. Business Insights

The EDA identifies several attributes that may be relevant to an Online Course Recommendation System:

1. Course topics can help match learners with subject interests.
2. Difficulty levels can support recommendations based on learner experience.
3. Course duration can support study-time preferences.
4. Course price can help filter courses by budget.
5. Certification availability can support career-oriented preferences.
6. Study material availability can help learners select suitable courses.
7. Learner activity and feedback may provide additional signals, subject to data quality validation.

These are potential uses of the available features, not yet validated model performance findings.

## 8. Recommendations

1. Investigate and address course identifier inconsistencies.
2. Confirm the correct unit of recommendation: course topic or individual course offering.
3. Preserve and document meaningful repeated learner interactions.
4. Validate categorical and numerical features before modeling.
5. Confirm the interpretation of enrollment, feedback, and engagement fields.
6. Use the EDA findings to inform later recommendation-system design.

## 9. Conclusion

Exploratory Data Analysis has been conducted to examine the dataset structure, course attributes, learner engagement, ratings, feedback, and feature relationships.

The analysis provides a foundation for understanding the available recommendation signals and highlights data quality limitations requiring attention before model development.

The next project phase will depend on confirmation of the recommendation unit and resolution or appropriate handling of identifier inconsistencies.
