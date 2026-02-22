import json
import re

def extract_demographics(text):
    """Extract age and gender from medical report text"""
    age = None
    gender = None
    
    # Extract age - look for patterns like "Age: 21", "21 Years", "Age - 35"
    age_patterns = [
        r'(?:Age|age|Age:|AGE)\s*[:\-]?\s*(\d+)',
        r'(\d+)\s*(?:Years|yrs|year|Yrs)',
        r'(?:Patient|pt|Pt)\s*(?:Age|age)\s*[:\-]?\s*(\d+)',
    ]
    
    for pattern in age_patterns:
        match = re.search(pattern, text)
        if match:
            age = match.group(1)
            break
    
    # Extract gender - look for patterns like "Sex: Male", "Gender: Female", "M/F"
    gender_patterns = [
        r'(?:Sex|Gender)\s*[:\-]?\s*(Male|Male|Female|Female|M|F)',
        r'\b(Male|Female)\b',
        r'\b(M|F)\b(?:\s|,|$)',
    ]
    
    for pattern in gender_patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            gender_val = match.group(1).lower()
            if gender_val in ['male', 'm']:
                gender = 'male'
            elif gender_val in ['female', 'f']:
                gender = 'female'
            break
    
    return age, gender


def analyze_report(text, age, gender):
    results = []

    with open("medical_ranges.json", "r") as f:
        ranges = json.load(f)

    # Auto-detect age and gender from report text
    detected_age, detected_gender = extract_demographics(text)
    
    # Use detected values if not provided
    if age is None or age == "" or age == "30":
        age = detected_age if detected_age else "30"
    if gender is None or gender == "" or gender == "male":
        gender = detected_gender if detected_gender else "male"
    
    # Normalize gender
    if gender:
        gender = gender.lower()
        if gender not in ["male", "female"]:
            gender = "male"
    else:
        gender = "male"

    # Helper function to check values
    def check_value(test_name, value, ref, key_prefix):
        if value < ref["min"]:
            key = f"{key_prefix}_low"
            status = "Low"
        elif value > ref["max"]:
            key = f"{key_prefix}_high"
            status = "High"
        else:
            key = f"{key_prefix}_normal"
            status = "Normal"
        
        return {
            "test": test_name,
            "value": value,
            "status": status,
            "translation_key": key
        }

    # Hemoglobin
    hb = re.search(r'Hemoglobin.*?(\d+\.?\d*)', text, re.IGNORECASE)
    if hb:
        value = float(hb.group(1))
        ref = ranges["Hemoglobin"].get(gender, ranges["Hemoglobin"]["male"])
        results.append(check_value("Hemoglobin", value, ref, "hemoglobin"))

    # Blood Sugar / Glucose
    sugar = re.search(r'(Blood Sugar|Glucose|FBS|RBS).*?(\d+\.?\d*)', text, re.IGNORECASE)
    if sugar:
        value = float(sugar.group(2))
        ref = ranges["Blood Sugar"]["default"]
        results.append(check_value("Blood Sugar", value, ref, "sugar"))

    # Hemoglobin A1C (HbA1c)
    hba1c = re.search(r'(HbA1c|Hemoglobin A1c|Glycated Hemoglobin).*?(\d+\.?\d*)', text, re.IGNORECASE)
    if hba1c:
        value = float(hba1c.group(2))
        ref = ranges["HbA1c"]["default"]
        results.append(check_value("HbA1c", value, ref, "hba1c"))

    # Total Cholesterol
    chol = re.search(r'(Total Cholesterol|Cholesterol).*?(\d+\.?\d*)', text, re.IGNORECASE)
    if chol:
        value = float(chol.group(2))
        ref = ranges["Cholesterol"]["default"]
        results.append(check_value("Total Cholesterol", value, ref, "cholesterol"))

    # Blood Pressure - Systolic
    bp_sys = re.search(r'(Systolic|BP|Systolic BP).*?(\d+)', text, re.IGNORECASE)
    if bp_sys:
        value = float(bp_sys.group(2))
        ref = ranges["Blood Pressure"]["systolic"]
        results.append(check_value("Blood Pressure (Systolic)", value, ref, "bp_sys"))

    # Blood Pressure - Diastolic
    bp_dia = re.search(r'(Diastolic).*?(\d+)', text, re.IGNORECASE)
    if bp_dia:
        value = float(bp_dia.group(2))
        ref = ranges["Blood Pressure"]["diastolic"]
        results.append(check_value("Blood Pressure (Diastolic)", value, ref, "bp_dia"))

    # RBC Count
    rbc = re.search(r'(RBC|Red Blood Cell).*?(\d+\.?\d*)', text, re.IGNORECASE)
    if rbc:
        value = float(rbc.group(2))
        ref = ranges["RBC"].get(gender, ranges["RBC"]["male"])
        results.append(check_value("RBC Count", value, ref, "rbc"))

    # WBC Count
    wbc = re.search(r'(WBC|White Blood Cell).*?(\d+\.?\d*)', text, re.IGNORECASE)
    if wbc:
        value = float(wbc.group(2))
        ref = ranges["WBC"]["default"]
        results.append(check_value("WBC Count", value, ref, "wbc"))

    # Platelets
    platelets = re.search(r'(Platelets|Platelet Count|Thrombocyte).*?(\d+\.?\d*)', text, re.IGNORECASE)
    if platelets:
        value = float(platelets.group(2))
        ref = ranges["Platelets"]["default"]
        results.append(check_value("Platelets", value, ref, "platelets"))

    # Uric Acid
    uric = re.search(r'(Uric Acid).*?(\d+\.?\d*)', text, re.IGNORECASE)
    if uric:
        value = float(uric.group(2))
        ref = ranges["Uric Acid"].get(gender, ranges["Uric Acid"]["male"])
        results.append(check_value("Uric Acid", value, ref, "uric_acid"))

    return results
