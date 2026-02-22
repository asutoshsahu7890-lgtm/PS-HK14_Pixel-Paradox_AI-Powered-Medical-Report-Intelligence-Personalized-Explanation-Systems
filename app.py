from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
from extractor import extract_text
from analyzer import analyze_report
from translator import translate_text
from voice import generate_voice
from health_recommendations import get_health_recommendations

app = Flask(__name__)
CORS(app)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return send_from_directory(".", "index.html")


@app.route("/results.html")
def results():
    return send_from_directory(".", "results.html")


@app.route("/login.html")
def login():
    return send_from_directory(".", "login.html")


@app.route("/signup.html")
def signup():
    return send_from_directory(".", "signup.html")


@app.route("/static/<path:filename>")
def serve_static(filename):
    return send_from_directory("static", filename)


@app.route("/analyze", methods=["POST"])
def analyze():
    try:
        # Check file
        if "file" not in request.files:
            return jsonify({"error": "No file uploaded"}), 400

        file = request.files["file"]

        if file.filename == "":
            return jsonify({"error": "Empty file name"}), 400

        # Save file
        file_path = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(file_path)

        # Extract text
        text = extract_text(file_path)

        print("🔍 Extracted Text:")
        print(text)

        if not text or text.strip() == "":
            return jsonify({"error": "No readable text found in PDF"}), 400

        # Get other fields
        age = request.form.get("age")
        gender = request.form.get("gender")
        language = request.form.get("language", "en")

        # Analyze report
        results = analyze_report(text, age, gender)

        if not results:
            return jsonify({"error": "No medical values detected in report"}), 400

        # Translate
        translated_results = translate_text(results, language)

        # Get health recommendations
        recommendations = get_health_recommendations(translated_results, age, gender)

        # Convert results to simple explanation text with SUMMARY FIRST
        explanation_text = ""
        
        # Add overall summary at the beginning
        if recommendations["summary"]:
            explanation_text += f"YOUR BLOOD TEST SUMMARY: {recommendations['summary']}\n\n"

        # Add individual test results
        for item in translated_results:
            explanation_text += f"{item['test']} is {item['status']}. {item['explanation']}\n"

        # Add recommendations to explanation
        if recommendations["diet_tips"]:
            explanation_text += "\n💚 DIET TIPS:\n"
            for tip in recommendations["diet_tips"][:5]:
                explanation_text += f"- {tip}\n"

        if recommendations["lifestyle_tips"]:
            explanation_text += "\n🌿 LIFESTYLE TIPS:\n"
            for tip in recommendations["lifestyle_tips"][:5]:
                explanation_text += f"- {tip}\n"

        if recommendations["recovery_plan"]:
            explanation_text += "\n💪 RECOVERY PLAN:\n"
            for tip in recommendations["recovery_plan"][:5]:
                explanation_text += f"- {tip}\n"

        # Generate full audio
        audio_path = generate_voice(explanation_text, language)

        # Generate summary-only audio in English
        summary_text_en = recommendations["summary"] if recommendations["summary"] else ""
        audio_summary_en = generate_voice(summary_text_en, "en") if summary_text_en else None

        # Generate summary-only audio in Hindi
        summary_text_hi = ""
        if recommendations["summary"]:
            # Translate summary to Hindi
            from translator import translate_single
            summary_text_hi = translate_single(recommendations["summary"], "hi")
        audio_summary_hi = generate_voice(summary_text_hi, "hi") if summary_text_hi else None

        return jsonify({
            "success": True,
            "results": translated_results,
            "recommendations": recommendations,
            "explanation_text": explanation_text,
            "audio": audio_path,
            "audio_summary_en": audio_summary_en,
            "audio_summary_hi": audio_summary_hi,
            "disclaimer": "This system is for informational purposes only. Please consult a doctor."
        })

    except Exception as e:
        print("❌ ERROR:", str(e))
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)
