import streamlit as st
import pandas as pd
import numpy as np
from expert_system.inference_engine import ArthritisExpertSystem
from expert_system.facts import PatientFacts
from utils.diagnosis_helper import DiagnosisHelper
import json

def main():
    st.set_page_config(
        page_title="Arthritis Diagnosis Expert System",
        page_icon="🩺",
        layout="wide"
    )
    
    st.title("🩺 Intelligent Arthritis Diagnosis Expert System")
    st.markdown("### Advanced Rule-Based Medical Diagnostic Tool")
    
    # Initialize session state
    if 'diagnosis_complete' not in st.session_state:
        st.session_state.diagnosis_complete = False
    if 'patient_data' not in st.session_state:
        st.session_state.patient_data = {}
    
    # Sidebar for navigation
    st.sidebar.title("Navigation")
    page = st.sidebar.selectbox("Choose a section:", 
                               ["Patient Information", "Symptoms Assessment", "Diagnosis Results", "About System"])
    
    if page == "Patient Information":
        patient_info_page()
    elif page == "Symptoms Assessment":
        symptoms_assessment_page()
    elif page == "Diagnosis Results":
        diagnosis_results_page()
    else:
        about_system_page()

def patient_info_page():
    st.header("📋 Patient Information")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Basic Demographics")
        age = st.slider("Age", 1, 100, 45)
        gender = st.selectbox("Gender", ["Male", "Female", "Other"])
        weight = st.number_input("Weight (kg)", 30, 200, 70)
        height = st.number_input("Height (cm)", 100, 220, 170)
        
        st.subheader("Lifestyle Factors")
        occupation = st.selectbox("Occupation Type", 
                                ["Sedentary", "Physical Labor", "Sports/Athletic", "Healthcare", "Other"])
        activity_level = st.selectbox("Physical Activity Level", 
                                    ["Sedentary", "Light", "Moderate", "High", "Very High"])
        smoking = st.selectbox("Smoking Status", ["Never", "Former", "Current"])
        alcohol = st.selectbox("Alcohol Consumption", ["None", "Light", "Moderate", "Heavy"])
    
    with col2:
        st.subheader("Medical History")
        family_history = st.multiselect("Family History of Arthritis", 
                                       ["Rheumatoid Arthritis", "Osteoarthritis", "Gout", 
                                        "Psoriatic Arthritis", "Ankylosing Spondylitis", "None"])
        
        previous_injuries = st.multiselect("Previous Joint Injuries", 
                                         ["Knee", "Hip", "Shoulder", "Wrist", "Ankle", 
                                          "Spine", "Elbow", "None"])
        
        medications = st.multiselect("Current Medications", 
                                   ["NSAIDs", "Corticosteroids", "DMARDs", "Biologics", 
                                    "Uric Acid Reducers", "None"])
        
        comorbidities = st.multiselect("Other Medical Conditions", 
                                     ["Diabetes", "Hypertension", "Heart Disease", 
                                      "Kidney Disease", "Psoriasis", "IBD", "None"])
        
        st.subheader("Duration of Symptoms")
        symptom_duration = st.selectbox("How long have you had joint symptoms?", 
                                      ["Less than 1 month", "1-3 months", "3-6 months", 
                                       "6 months - 1 year", "1-2 years", "More than 2 years"])
    
    # Store patient data
    st.session_state.patient_data.update({
        'age': age,
        'gender': gender,
        'weight': weight,
        'height': height,
        'occupation': occupation,
        'activity_level': activity_level,
        'smoking': smoking,
        'alcohol': alcohol,
        'family_history': family_history,
        'previous_injuries': previous_injuries,
        'medications': medications,
        'comorbidities': comorbidities,
        'symptom_duration': symptom_duration
    })
    
    if st.button("Save Patient Information", type="primary"):
        st.success("Patient information saved successfully!")
        st.info("Please proceed to 'Symptoms Assessment' to continue.")

def symptoms_assessment_page():
    st.header("🔍 Comprehensive Symptoms Assessment")
    
    if not st.session_state.patient_data:
        st.warning("Please complete Patient Information first.")
        return
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Joint Pain Assessment")
        joint_pain_locations = st.multiselect("Affected Joint Locations", 
                                            ["Fingers (PIP)", "Fingers (DIP)", "Fingers (MCP)", 
                                             "Wrists", "Elbows", "Shoulders", "Knees", "Hips", 
                                             "Ankles", "Toes", "Spine (Cervical)", "Spine (Lumbar)", 
                                             "Sacroiliac joints"])
        
        pain_pattern = st.selectbox("Pain Pattern", 
                                  ["Symmetrical", "Asymmetrical", "Migratory", "Single Joint"])
        
        pain_intensity = st.slider("Average Pain Intensity (0-10)", 0, 10, 5)
        
        pain_timing = st.multiselect("When is pain worse?", 
                                   ["Morning", "Evening", "Night", "After activity", 
                                    "After rest", "Weather changes"])
        
        morning_stiffness = st.selectbox("Morning Stiffness Duration", 
                                       ["None", "Less than 30 minutes", "30-60 minutes", 
                                        "1-2 hours", "More than 2 hours"])
        
        st.subheader("Physical Symptoms")
        joint_swelling = st.multiselect("Joint Swelling", 
                                      ["Fingers", "Wrists", "Knees", "Ankles", "None"])
        
        joint_warmth = st.multiselect("Joint Warmth/Heat", 
                                    ["Fingers", "Wrists", "Knees", "Ankles", "None"])
        
        joint_redness = st.multiselect("Joint Redness", 
                                     ["Fingers", "Wrists", "Knees", "Ankles", "None"])
        
        joint_deformity = st.multiselect("Joint Deformity", 
                                       ["Swan neck deformity", "Boutonniere deformity", 
                                        "Ulnar deviation", "Joint enlargement", "None"])
        
        range_of_motion = st.selectbox("Range of Motion", 
                                     ["Normal", "Mildly limited", "Moderately limited", "Severely limited"])
    
    with col2:
        st.subheader("Systemic Symptoms")
        constitutional_symptoms = st.multiselect("General Symptoms", 
                                               ["Fatigue", "Fever", "Weight loss", "Malaise", 
                                                "Sleep disturbance", "None"])
        
        skin_symptoms = st.multiselect("Skin Symptoms", 
                                     ["Psoriatic plaques", "Nail pitting", "Rash", 
                                      "Subcutaneous nodules", "Tophi", "None"])
        
        eye_symptoms = st.multiselect("Eye Symptoms", 
                                    ["Dry eyes", "Red eyes", "Eye pain", "Vision changes", "None"])
        
        other_symptoms = st.multiselect("Other Symptoms", 
                                      ["Muscle weakness", "Raynaud's phenomenon", 
                                       "Dry mouth", "Hair loss", "Numbness/tingling", "None"])
        
        st.subheader("Specific Arthritis Indicators")
        
        # RA specific
        ra_symptoms = st.multiselect("Rheumatoid Arthritis Specific", 
                                   ["Rheumatoid nodules", "Prolonged morning stiffness", 
                                    "Symmetrical small joint involvement", 
                                    "Positive rheumatoid factor (if known)", "None"])
        
        # Gout specific
        gout_symptoms = st.multiselect("Gout Specific", 
                                     ["Sudden severe pain attacks", "Big toe involvement", 
                                      "Crystal deposits (tophi)", "Kidney stones history", 
                                      "High uric acid (if known)", "None"])
        
        # Psoriatic arthritis specific
        psa_symptoms = st.multiselect("Psoriatic Arthritis Specific", 
                                    ["Psoriasis skin lesions", "Nail changes", 
                                     "Asymmetrical joint involvement", "Dactylitis (sausage digits)", 
                                     "Enthesitis", "None"])
        
        # OA specific
        oa_symptoms = st.multiselect("Osteoarthritis Specific", 
                                   ["Joint crepitus", "Bone spurs", "Joint enlargement", 
                                    "Pain worse with activity", "Relief with rest", "None"])
    
    # Store symptom data
    symptom_data = {
        'joint_pain_locations': joint_pain_locations,
        'pain_pattern': pain_pattern,
        'pain_intensity': pain_intensity,
        'pain_timing': pain_timing,
        'morning_stiffness': morning_stiffness,
        'joint_swelling': joint_swelling,
        'joint_warmth': joint_warmth,
        'joint_redness': joint_redness,
        'joint_deformity': joint_deformity,
        'range_of_motion': range_of_motion,
        'constitutional_symptoms': constitutional_symptoms,
        'skin_symptoms': skin_symptoms,
        'eye_symptoms': eye_symptoms,
        'other_symptoms': other_symptoms,
        'ra_symptoms': ra_symptoms,
        'gout_symptoms': gout_symptoms,
        'psa_symptoms': psa_symptoms,
        'oa_symptoms': oa_symptoms
    }
    
    st.session_state.patient_data.update(symptom_data)
    
    if st.button("Analyze Symptoms & Generate Diagnosis", type="primary"):
        with st.spinner("Running expert system analysis..."):
            # Run the expert system
            expert_system = ArthritisExpertSystem()
            patient_facts = PatientFacts(st.session_state.patient_data)
            
            diagnosis_results = expert_system.diagnose(patient_facts)
            st.session_state.diagnosis_results = diagnosis_results
            st.session_state.diagnosis_complete = True
            
        st.success("Diagnosis completed! Please check the 'Diagnosis Results' section.")
        st.rerun()

def diagnosis_results_page():
    st.header("📊 Diagnosis Results")
    
    if not st.session_state.get('diagnosis_complete', False):
        st.warning("Please complete the symptoms assessment first to see diagnosis results.")
        return
    
    results = st.session_state.get('diagnosis_results', {})
    
    if not results:
        st.error("No diagnosis results available. Please run the assessment again.")
        return
    
    # Main diagnosis summary
    st.subheader("🎯 Primary Diagnosis")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Most Likely Diagnosis", 
                 results.get('primary_diagnosis', 'Unknown'), 
                 f"{results.get('primary_confidence', 0):.1f}% confidence")
    
    with col2:
        st.metric("Rules Triggered", results.get('total_rules_fired', 0))
    
    with col3:
        st.metric("Risk Level", results.get('severity_assessment', 'Unknown'))
    
    # Detailed diagnosis breakdown
    st.subheader("📈 Detailed Analysis")
    
    if 'all_diagnoses' in results:
        df_diagnoses = pd.DataFrame(results['all_diagnoses'])
        if not df_diagnoses.empty:
            st.dataframe(df_diagnoses, use_container_width=True)
    
    # Reasoning chain
    st.subheader("🔗 Diagnostic Reasoning Chain")
    
    if 'fired_rules' in results:
        for i, rule in enumerate(results['fired_rules'], 1):
            with st.expander(f"Rule {i}: {rule.get('rule_name', 'Unknown Rule')}"):
                st.write(f"**Condition:** {rule.get('condition', 'N/A')}")
                st.write(f"**Conclusion:** {rule.get('conclusion', 'N/A')}")
                st.write(f"**Weight:** {rule.get('weight', 0)}")
                if rule.get('explanation'):
                    st.write(f"**Explanation:** {rule.get('explanation')}")
    
    # Recommendations
    st.subheader("💡 Recommendations")
    
    recommendations = results.get('recommendations', [])
    if recommendations:
        for rec in recommendations:
            st.info(rec)
    else:
        st.info("Please consult with a healthcare professional for proper diagnosis and treatment.")
    
    # Generate report
    if st.button("Generate Detailed Report", type="primary"):
        report = DiagnosisHelper.generate_report(st.session_state.patient_data, results)
        
        st.subheader("📄 Comprehensive Diagnostic Report")
        st.text_area("Report Content", report, height=400)
        
        # Download button for report
        st.download_button(
            label="Download Report",
            data=report,
            file_name="arthritis_diagnosis_report.txt",
            mime="text/plain"
        )

def about_system_page():
    st.header("ℹ️ About the Arthritis Diagnosis Expert System")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("System Overview")
        st.markdown("""
        This intelligent expert system uses advanced rule-based reasoning to assist in arthritis diagnosis.
        The system incorporates:
        
        - **100+ Medical Rules**: Comprehensive knowledge base covering multiple arthritis types
        - **Forward Chaining**: Systematic inference from symptoms to diagnosis
        - **Pattern Matching**: Advanced symptom pattern recognition
        - **Confidence Scoring**: Probabilistic assessment of diagnostic certainty
        """)
        
        st.subheader("Covered Arthritis Types")
        arthritis_types = [
            "Rheumatoid Arthritis (RA)",
            "Osteoarthritis (OA)", 
            "Gout",
            "Psoriatic Arthritis",
            "Ankylosing Spondylitis",
            "Juvenile Arthritis",
            "Reactive Arthritis",
            "Infectious Arthritis"
        ]
        
        for arthritis_type in arthritis_types:
            st.write(f"✓ {arthritis_type}")
    
    with col2:
        st.subheader("System Architecture")
        st.markdown("""
        **Knowledge Base Components:**
        - Clinical symptoms and signs
        - Laboratory findings
        - Imaging characteristics
        - Patient demographics
        - Disease progression patterns
        
        **Inference Engine Features:**
        - Forward chaining algorithm
        - Conflict resolution strategies
        - Certainty factor calculations
        - Rule prioritization
        
        **Important Disclaimer:**
        This system is designed as a diagnostic aid and should not replace professional medical consultation.
        Always consult qualified healthcare providers for definitive diagnosis and treatment.
        """)
        
        st.subheader("System Statistics")
        st.metric("Total Rules", "120+")
        st.metric("Symptom Patterns", "50+") 
        st.metric("Diagnostic Categories", "8")
        st.metric("Confidence Levels", "5")

if __name__ == "__main__":
    main()
