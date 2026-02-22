def get_health_recommendations(results, age, gender):
    """
    Analyzes test results and provides personalized health recommendations
    """
    recommendations = {
        "summary": "",
        "diet_tips": [],
        "lifestyle_tips": [],
        "warning_signs": [],
        "recovery_plan": [],
        "prevention_tips": [],
        "doctor_visit": ""
    }
    
    # Analyze each abnormal result
    abnormal_count = 0
    critical_issues = []
    
    for item in results:
        status = item.get("status", "Normal")
        test_name = item.get("test", "")
        value = item.get("value", 0)
        
        if status != "Normal":
            abnormal_count += 1
            
            # Get recommendations based on test type
            test_recs = get_test_recommendations(test_name, status, value, age, gender)
            recommendations["diet_tips"].extend(test_recs["diet"])
            recommendations["lifestyle_tips"].extend(test_recs["lifestyle"])
            recommendations["recovery_plan"].extend(test_recs["recovery"])
            recommendations["prevention_tips"].extend(test_recs["prevention"])
            recommendations["warning_signs"].extend(test_recs["warnings"])
            
            if test_recs["critical"]:
                critical_issues.append(test_name)
    
    # Generate overall summary
    if abnormal_count == 0:
        recommendations["summary"] = "Great news! All your test results are within normal range. Keep up the good work with your healthy lifestyle!"
        recommendations["doctor_visit"] = "Continue regular check-ups once a year."
    elif len(critical_issues) > 0:
        recommendations["summary"] = f"You have {abnormal_count} test result(s) that need attention. Please consult a doctor immediately for: {', '.join(critical_issues)}."
        recommendations["doctor_visit"] = "Visit a doctor as soon as possible for these critical issues."
    else:
        recommendations["summary"] = f"You have {abnormal_count} test result(s) slightly outside normal range. Follow the recommendations below to improve your health."
        recommendations["doctor_visit"] = "Schedule a follow-up appointment with your doctor within 2-4 weeks."
    
    # Add general health tips
    recommendations["diet_tips"] = list(set(recommendations["diet_tips"]))
    recommendations["lifestyle_tips"] = list(set(recommendations["lifestyle_tips"]))
    recommendations["prevention_tips"] = list(set(recommendations["prevention_tips"]))
    recommendations["warning_signs"] = list(set(recommendations["warning_signs"]))
    
    # Add general tips for everyone
    general_tips = get_general_health_tips(age, gender)
    recommendations["diet_tips"].extend(general_tips["diet"])
    recommendations["lifestyle_tips"].extend(general_tips["lifestyle"])
    
    return recommendations


def get_test_recommendations(test_name, status, value, age, gender):
    """Get specific recommendations for each test"""
    
    recommendations = {
        "diet": [],
        "lifestyle": [],
        "recovery": [],
        "prevention": [],
        "warnings": [],
        "critical": False
    }
    
    test_lower = test_name.lower()
    
    # Hemoglobin
    if "hemoglobin" in test_lower:
        if status == "Low":
            recommendations["diet"] = [
                "Eat iron-rich foods: spinach, lentils, red meat, beans",
                "Add vitamin C rich foods to help iron absorption: citrus fruits, tomatoes",
                "Eat folate-rich foods: leafy greens, bananas, avocados"
            ]
            recommendations["lifestyle"] = [
                "Get adequate sleep (7-8 hours)",
                "Avoid smoking and alcohol",
                "Exercise regularly but don't overdo it"
            ]
            recommendations["recovery"] = [
                "Take iron supplements as prescribed by doctor",
                "Eat small, frequent meals",
                "Drink plenty of water"
            ]
            recommendations["prevention"] = [
                "Include iron-rich foods in your daily diet",
                "Get regular blood tests",
                "Women should pay attention during menstruation"
            ]
            recommendations["warnings"] = [
                "Extreme fatigue or weakness",
                "Shortness of breath during normal activities",
                "Pale skin and dizziness"
            ]
            if value < 10:
                recommendations["critical"] = True
                
        elif status == "High":
            recommendations["diet"] = [
                "Avoid iron-rich supplements",
                "Reduce red meat consumption",
                "Stay hydrated with plenty of water"
            ]
            recommendations["lifestyle"] = [
                "Don'tate blood (if recommended by doctor)",
                "Avoid iron supplements",
                "Stay physically active"
            ]
            recommendations["recovery"] = [
                "Consult doctor for phlebotomy if needed",
                "Monitor hemoglobin levels regularly"
            ]
            recommendations["prevention"] = [
                "Avoid unnecessary iron supplements",
                "Regular check-ups"
            ]
            recommendations["warnings"] = [
                "Headaches and dizziness",
                "Itching",
                "Unexplained weight loss"
            ]
    
    # Blood Sugar
    elif "sugar" in test_lower or "glucose" in test_lower or "hba1c" in test_lower:
        if status == "High":
            recommendations["diet"] = [
                "Reduce sugar and sweets intake",
                "Eat complex carbohydrates: whole grains, brown rice",
                "Include fiber-rich foods: vegetables, fruits",
                "Avoid processed foods and white bread",
                "Eat small, frequent meals"
            ]
            recommendations["lifestyle"] = [
                "Exercise 30 minutes daily",
                "Walk after meals",
                "Manage stress through meditation",
                "Get adequate sleep (7-8 hours)"
            ]
            recommendations["recovery"] = [
                "Monitor blood sugar levels regularly",
                "Take medications as prescribed",
                "Follow diabetic diet plan"
            ]
            recommendations["prevention"] = [
                "Maintain healthy weight",
                "Exercise regularly",
                "Limit sugary drinks and snacks"
            ]
            recommendations["warnings"] = [
                "Excessive thirst and urination",
                "Blurred vision",
                "Slow healing wounds",
                "Unexplained fatigue"
            ]
            recommendations["critical"] = value > 200
        elif status == "Low":
            recommendations["diet"] = [
                "Eat small, frequent meals",
                "Include complex carbs in diet",
                "Don't skip meals"
            ]
            recommendations["lifestyle"] = [
                "Carry sugar tablets for emergencies",
                "Avoid excessive exercise without food"
            ]
            recommendations["warnings"] = [
                "Shaking and sweating",
                "Confusion",
                "Loss of consciousness"
            ]
    
    # Cholesterol
    elif "cholesterol" in test_lower:
        if status == "High":
            recommendations["diet"] = [
                "Reduce saturated fats: butter, cheese, fatty meats",
                "Eat heart-healthy foods: oats, beans, apples",
                "Include omega-3: fish, walnuts, flaxseed",
                "Eat soluble fiber: oats, barley, fruits"
            ]
            recommendations["lifestyle"] = [
                "Exercise at least 30 minutes daily",
                "Lose excess weight",
                "Quit smoking",
                "Limit alcohol consumption"
            ]
            recommendations["recovery"] = [
                "Take cholesterol medications as prescribed",
                "Follow low-fat diet plan"
            ]
            recommendations["prevention"] = [
                "Regular exercise",
                "Healthy diet rich in fiber",
                "Maintain healthy weight"
            ]
            recommendations["warnings"] = [
                "Chest pain",
                "Shortness of breath",
                "Heart palpitations"
            ]
            recommendations["critical"] = value > 240
    
    # Blood Pressure
    elif "pressure" in test_lower or "bp" in test_lower:
        if status == "High":
            recommendations["diet"] = [
                "Reduce salt intake (less than 2300mg/day)",
                "Eat potassium-rich foods: bananas, potatoes",
                "Follow DASH diet",
                "Limit processed foods"
            ]
            recommendations["lifestyle"] = [
                "Exercise regularly (walking, swimming)",
                "Manage stress through meditation/yoga",
                "Maintain healthy weight",
                "Limit alcohol",
                "Quit smoking"
            ]
            recommendations["recovery"] = [
                "Monitor BP daily",
                "Take BP medications as prescribed",
                "Reduce caffeine intake"
            ]
            recommendations["prevention"] = [
                "Maintain healthy weight",
                "Exercise regularly",
                "Limit sodium intake",
                "Manage stress"
            ]
            recommendations["warnings"] = [
                "Severe headache",
                "Chest pain",
                "Difficulty breathing",
                "Vision changes"
            ]
            recommendations["critical"] = value > 180 or "systolic" in test_lower and value > 160
        elif status == "Low":
            recommendations["diet"] = [
                "Increase salt intake slightly",
                "Drink more fluids",
                "Eat small frequent meals"
            ]
            recommendations["lifestyle"] = [
                "Stand up slowly from sitting position",
                "Avoid prolonged standing",
                "Wear compression stockings"
            ]
            recommendations["warnings"] = [
                "Dizziness or fainting",
                "Fatigue",
                "Blurred vision"
            ]
    
    # RBC
    elif "rbc" in test_lower:
        if status == "Low":
            recommendations["diet"] = [
                "Eat iron-rich foods: meat, spinach, lentils",
                "Take vitamin B12 supplements",
                "Eat foods rich in copper: oysters, nuts"
            ]
            recommendations["lifestyle"] = [
                "Get adequate rest",
                "Avoid strenuous exercise until improved"
            ]
            recommendations["warnings"] = [
                "Extreme fatigue",
                "Shortness of breath",
                "Pale skin"
            ]
            recommendations["critical"] = True
        elif status == "High":
            recommendations["diet"] = [
                "Stay hydrated",
                "Avoid iron supplements"
            ]
            recommendations["lifestyle"] = [
                "Avoid smoking",
                "Limit alcohol"
            ]
            recommendations["warnings"] = [
                "Headaches",
                "Dizziness"
            ]
    
    # WBC
    elif "wbc" in test_lower:
        if status == "High":
            recommendations["diet"] = [
                "Eat immune-boosting foods: fruits, vegetables",
                "Include garlic and ginger in diet"
            ]
            recommendations["lifestyle"] = [
                "Get plenty of rest",
                "Avoid crowded places if feeling unwell"
            ]
            recommendations["warnings"] = [
                "Fever",
                "Infection symptoms"
            ]
            recommendations["critical"] = value > 20000
        elif status == "Low":
            recommendations["diet"] = [
                "Eat nutrient-rich foods",
                "Include protein in every meal"
            ]
            recommendations["lifestyle"] = [
                "Avoid crowded places",
                "Practice good hygiene",
                "Get adequate sleep"
            ]
            recommendations["warnings"] = [
                "Frequent infections",
                "Slow healing"
            ]
    
    # Platelets
    elif "platelet" in test_lower:
        if status == "Low":
            recommendations["diet"] = [
                "Eat iron-rich foods: leafy greens, red meat",
                "Include vitamin K foods: broccoli, spinach",
                "Eat foods rich in folate: beans, citrus fruits"
            ]
            recommendations["lifestyle"] = [
                "Avoid contact sports",
                "Use soft toothbrush",
                "Be careful with sharp objects"
            ]
            recommendations["warnings"] = [
                "Easy bruising",
                "Bleeding gums",
                "Nosebleeds",
                "Blood in urine or stool"
            ]
            recommendations["critical"] = value < 50000
        elif status == "High":
            recommendations["diet"] = [
                "Stay hydrated",
                "Eat anti-inflammatory foods"
            ]
            recommendations["lifestyle"] = [
                "Exercise regularly",
                "Avoid smoking"
            ]
            recommendations["warnings"] = [
                "Headaches",
                "Numbness in extremities"
            ]
    
    # Uric Acid
    elif "uric" in test_lower or "acid" in test_lower:
        if status == "High":
            recommendations["diet"] = [
                "Avoid purine-rich foods: red meat, organ meats",
                "Limit seafood intake",
                "Avoid alcohol, especially beer",
                "Reduce fructose corn syrup",
                "Eat cherries"
            ]
            recommendations["lifestyle"] = [
                "Lose weight gradually",
                "Exercise regularly",
                "Stay hydrated"
            ]
            recommendations["recovery"] = [
                "Take medications as prescribed",
                "Apply ice to affected joints"
            ]
            recommendations["prevention"] = [
                "Maintain healthy weight",
                "Stay hydrated",
                "Limit alcohol"
            ]
            recommendations["warnings"] = [
                "Severe joint pain (especially big toe)",
                "Swelling in joints",
                "Redness in joints"
            ]
            recommendations["critical"] = value > 9
    
    return recommendations


def get_general_health_tips(age, gender):
    """General health tips for everyone"""
    tips = {
        "diet": [
            "Drink 8-10 glasses of water daily",
            "Eat a balanced diet with fruits and vegetables",
            "Include protein in every meal",
            "Limit processed foods and sugar"
        ],
        "lifestyle": [
            "Exercise for at least 30 minutes daily",
            "Get 7-8 hours of sleep every night",
            "Manage stress through meditation or hobbies",
            "Get regular health check-ups"
        ]
    }
    
    # Age-specific tips
    if age:
        try:
            age = int(age)
            if age > 50:
                tips["diet"].extend([
                    "Include calcium and vitamin D",
                    "Eat foods rich in omega-3",
                    "Increase fiber intake"
                ])
                tips["lifestyle"].extend([
                    "Do weight-bearing exercises",
                    "Get bone density checks"
                ])
        except:
            pass
    
    return tips
