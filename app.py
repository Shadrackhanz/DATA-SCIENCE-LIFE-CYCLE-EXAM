import streamlit as st
import pandas as pd
import numpy as np
import joblib

# Load the model and dataset

model = joblib.load("B28760_B40823_recommended_model.pkl")

data = pd.read_csv(
    r"C:\Users\USER\Desktop\B28760_B40823_clean.csv",
    sep=";",
    quoting=3
)

data.columns = data.columns.str.strip('" \t')

data['Target'] = data['Target'].astype(str).str.strip(' " ')

# Obtain predictor columns used when training the model
feature_columns = list(model.feature_names_in_)

# Keep only the predictors used by the model
data = data[feature_columns]

# Categorical variables
categorical_vars = ['Marital status','Application mode','Application order','Course','Daytime/evening attendance\t',
    'Previous qualification','Nacionality',"Mother's qualification","Father's qualification","Mother's occupation",
    "Father's occupation",'Displaced','Educational special needs','Debtor','Tuition fees up to date','Gender','Scholarship holder',
                    'International']

st.set_page_config(page_title="Student Outcome Prediction",layout="wide")

st.title(" First-Semester Student Outcome Prediction")
st.write("This application predicts a student's likely academic ""outcome using first-semester information.")

st.info("The predictions are intended to support early student ""intervention and should not replace human judgement.")


st.header("Student Information")

user_inputs = {}

col1, col2 = st.columns(2)

for i, feature in enumerate(feature_columns):

    # Alternate input fields between two columns
    current_col = col1 if i % 2 == 0 else col2

    with current_col:

        if feature in categorical_vars:

            options = sorted(data[feature].dropna().unique().tolist())

            user_inputs[feature] = st.selectbox(feature,options=options)

        else:

            minimum = float(data[feature].min())
            maximum = float(data[feature].max())
            median = float(data[feature].median())

            is_integer = pd.api.types.is_integer_dtype(data[feature])

            step = 1.0 if is_integer else 0.1

            user_inputs[feature] = st.number_input(feature,min_value=minimum,max_value=maximum,value=median,step=step)

#  Prediction section

st.divider()
st.header("Prediction")

if st.button("Predict Student Outcome", type="primary"):

    # Convert user inputs into a DataFrame
    input_data = pd.DataFrame([user_inputs],columns=feature_columns)

    # Predict the outcome
    prediction = model.predict(input_data)[0]

    # Obtain class probabilities
    probabilities = model.predict_proba(input_data)[0]

    classes = model.classes_

    st.subheader("Predicted Outcome")

    if prediction == "Dropout":
        st.error("Predicted outcome: Dropout")

    elif prediction == "Enrolled":
        st.warning("Predicted outcome: Enrolled")

    else:
        st.success("Predicted outcome: Graduate")

    
    #  Display probabilities

    st.subheader("Prediction Probabilities")

    probability_data = pd.DataFrame({"Outcome": classes,"Probability": probabilities})

    probability_data["Probability (%)"] = (probability_data["Probability"] * 100)

    st.bar_chart(probability_data.set_index("Outcome")["Probability (%)"])

    st.dataframe(probability_data[["Outcome", "Probability (%)"]].round(2),hide_index=True )

    
    #  Recommendation panel
    

    st.divider()
    st.header("Recommendation Panel")

    if prediction == "Dropout":

        st.warning("Early intervention is recommended.")

        st.write("""
        Suggested actions:
        - Arrange an academic support meeting with the student.
        - Identify possible financial or tuition-related challenges.
        - Assess attendance and academic engagement.
        - Provide academic counselling and appropriate referrals.
        """)

    elif prediction == "Enrolled":

        st.info("Continued monitoring and academic support are recommended.")

        st.write("""
        Suggested actions:
        - Monitor academic progress and attendance.
        - Encourage participation in academic support programmes.
        - Identify subjects where additional assistance may be needed.
        - Maintain regular communication with the student.
        """)

    else:

        st.success("The model predicts a Graduate outcome.")

        st.write("""
        Suggested actions:
        - Continue providing academic support.
        - Encourage consistent academic engagement.
        - Monitor progress to ensure the student remains on track.
        """)

    st.caption(
        "Important: These are supportive recommendations, "
        "not definitive conclusions about a student's future. "
        "A staff member should review the student's circumstances."
    )