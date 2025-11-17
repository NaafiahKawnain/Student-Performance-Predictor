import streamlit as st
import pandas as pd
import joblib
import numpy as np

# Load saved model and preprocessor
model = joblib.load('best_student_model.pkl')
preprocessor = joblib.load('preprocessor.pkl')

# Page config
st.set_page_config(page_title="Student Performance Predictor", page_icon="🎓", layout="wide")

st.title("🎓 Student Performance Predictor")
st.markdown("**Predict student pass/fail risk early to enable timely interventions**")
st.markdown("---")
# two columns for better layout
col1, col2 = st.columns(2)

with col1:
    st.subheader("📚 Academic Information")
    G1 = st.number_input("Grade Period 1 (G1)", min_value=0, max_value=20, value=12, step=1, 
                         help="Grade from first grading period (0-20)")
    G2 = st.number_input("Grade Period 2 (G2)", min_value=0, max_value=20, value=12, step=1,
                         help="Grade from second grading period (0-20)")
    studytime = st.selectbox("Weekly Study Time", 
                             options=[1, 2, 3, 4],
                             format_func=lambda x: {1: "<2 hours", 2: "2-5 hours", 3: "5-10 hours", 4: ">10 hours"}[x],
                             index=2)
    failures = st.number_input("Past Class Failures", min_value=0, max_value=4, value=0, step=1)
    absences = st.number_input("Number of Absences (this semester)", min_value=0, max_value=90, value=5, step=1,
                               help="Total days absent (90 working days in a semester)")

with col2:
    st.subheader("👨‍👩‍👧‍👦 Family & Support")
    
    # Home support factors
    famsup = st.checkbox("Family Educational Support", value=True)
    schoolsup = st.checkbox("Extra School Support", value=False)
    paid = st.checkbox("Paid Tutoring", value=False)
    famrel = st.selectbox("Family Relationship Quality", 
                          options=[1, 2, 3, 4, 5],
                          format_func=lambda x: {1: "Very bad", 2: "Bad", 3: "Neutral", 4: "Good", 5: "Excellent"}[x],
                          index=3)
    
    # Calculate home support score
    home_support = int(famsup) + int(schoolsup) + int(paid) + int(famrel >= 4)
    st.info(f"**Home Support Score:** {home_support}/4")
    
    # Demographics
    st.subheader("ℹ️ Student Info")
    age = st.number_input("Age", min_value=15, max_value=22, value=16, step=1)
    sex = st.selectbox("Sex", ['F', 'M'])
    
    # Additional factors
    st.subheader("🎯 Behavioral Factors")
    freetime = st.slider("Free Time After School (1-5)", 1, 5, 3,
                        help="1 = Very low, 5 = Very high")
    goout = st.slider("Going Out with Friends (1-5)", 1, 5, 3,
                     help="1 = Very low, 5 = Very high")
    health = st.slider("Health Status (1-5)", 1, 5, 4,
                      help="1 = Very bad, 5 = Very good")

st.markdown("---")

if st.button("🔮 Predict Performance", type="primary", use_container_width=True):
    input_data = pd.DataFrame({
        'famsize': ['GT3'],  # Default
        'Pstatus': ['T'],  # Default together
        'Medu': [3],  # Default medium education
        'Fedu': [3],
        'studytime': [studytime],
        'failures': [failures],
        'absences': [absences],
        'G1': [G1],
        'G2': [G2],
        'famrel': [famrel],
        'freetime': [freetime],
        'goout': [goout],
        'health': [health],
        'home_support': [home_support] 
    })
    
    # Predict
    X_input = preprocessor.transform(input_data)
    prediction = model.predict(X_input)[0]
    prob = model.predict_proba(X_input)[0]
    
    # Calculate attendance rate for display
    attendance_rate = ((90 - absences) / 90) * 100
    
    st.markdown("---")
    
    # Show result with visual indicators
    col_result1, col_result2 = st.columns(2)
    
    with col_result1:
        if prediction == 1:
            st.success(f"### ✅ Prediction: PASS")
            st.metric("Pass Probability", f"{prob[1]*100:.1f}%", delta="Good Standing")
            st.balloons()
        else:
            st.error(f"### ❌ Prediction: FAIL")
            st.metric("Fail Probability", f"{prob[0]*100:.1f}%", delta="At Risk", delta_color="inverse")
            st.warning("💡 **Recommendation:** Immediate intervention needed")
    
    with col_result2:
        st.subheader("📊 Key Metrics")
        st.metric("Attendance Rate", f"{attendance_rate:.1f}%")
        st.metric("Current Grade Average", f"{(G1 + G2) / 2:.1f}/20")
        st.metric("Home Support Level", f"{home_support}/4")
    
    # Risk factor analysis
    st.markdown("---")
    st.subheader("⚠️ Risk Factor Analysis")
    
    risk_factors = []
    
    if failures > 0:
        risk_factors.append(f"🔴 **Past Failures:** {failures} - Strong predictor of future struggles")
    if absences > 12:
        risk_factors.append(f"🟠 **High Absences:** {absences} days ({100-attendance_rate:.1f}% absence rate)")
    if G2 < 10:
        risk_factors.append(f"🟠 **Low G2 Grade:** {G2}/20 - Below passing threshold")
    if G2 == 10:
        risk_factors.append(f"🟠 **Risky G2 Grade:** {G2}/20 - Just at the passing threshold")
    if studytime < 2:
        risk_factors.append(f"🟡 **Low Study Time:** Less than 2 hours/week")
    if home_support < 2:
        risk_factors.append(f"🟡 **Limited Home Support:** Score {home_support}/4")
    if goout > 4:
        risk_factors.append(f"🟡 **High Social Activity:** May impact study focus")
    
    if risk_factors:
        for factor in risk_factors:
            st.markdown(factor)
    else:
        st.success("✅ No major risk factors detected! Student appears to be on track.")
    
    # Actionable recommendations
    st.markdown("---")
    st.subheader("💡 Recommended Interventions")
    
    interventions = []
        
    if failures > 0:
         interventions.append("- **Academic Support:** Enroll in remedial classes for failed subjects")
    if absences > 12:
          interventions.append("- **Attendance Monitoring:** Weekly check-ins with counselor")
    if studytime < 2:
        interventions.append("- **Study Skills Workshop:** Teach effective study techniques")
    if home_support < 2:
        interventions.append("- **Parent Engagement:** Schedule parent-teacher meeting")
    if G2 <= 10:
        interventions.append("- **Tutoring:** Pair with peer tutor or assign mentor")
    if goout > 4:
        interventions.append("- **Time Management:** Help balance social life and studies")
        
    if interventions:
        for i in interventions:
            st.markdown(i)
    else:
            st.markdown("- **General Support:** Regular progress monitoring recommended")
else:
    st.success("Student is performing well! Continue current support level.")

# Footer
st.markdown("---")
st.caption("🎓 Built with Gradient Boosting ML model | Accuracy: 91% | Trained on student performance data")