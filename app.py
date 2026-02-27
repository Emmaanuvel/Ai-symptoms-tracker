from flask import Flask, render_template, request, jsonify, session
import os
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'your-secret-key-change-in-production')

# Lazy-loaded classifier placeholder
classifier = None

def load_model():
    """Lazy-load the transformers pipeline to avoid heavy imports at startup."""
    global classifier
    if classifier is not None:
        return
    try:
        import torch
        from transformers import pipeline

        device = 0 if torch.cuda.is_available() else -1
        print("Loading AI model (this may take a minute on first load)...")
        classifier = pipeline(
            "zero-shot-classification",
            model="facebook/bart-large-mnli",
            device=device,
            cache_dir="./model_cache"
        )
        print(f"✓ Model loaded successfully. Using device: {'GPU' if device == 0 else 'CPU'}")
    except Exception as e:
        print(f"Error loading model: {e}")
        classifier = None

# Common symptoms and possible conditions mapping
CONDITION_CANDIDATES = [
    "common cold",
    "flu",
    "allergies",
    "migraine",
    "asthma",
    "COVID-19",
    "strep throat",
    "urinary tract infection",
    "gastroenteritis",
    "bronchitis",
    "sinusitis"
]

SYMPTOM_REMEDIES = {
    "headache": "Drink water, rest in a dark room, consider over-the-counter pain relief",
    "fever": "Stay hydrated, rest, monitor temperature regularly",
    "cough": "Stay hydrated, use throat lozenges, avoid irritants",
    "sore_throat": "Drink warm fluids, use throat lozenges, rest",
    "congestion": "Use steam inhalation, stay hydrated, nasal saline drops",
    "fatigue": "Rest, ensure adequate sleep, stay hydrated",
    "body_ache": "Rest, warm compress, over-the-counter pain relief",
    "nausea": "Stay hydrated with small sips, eat bland foods when ready"
}

def analyze_symptoms(user_input):
    """
    Analyze user's symptom description and provide possible conditions
    """
    # Ensure the model is loaded on first use. If loading fails, return a safe message.
    if classifier is None:
        load_model()
        if classifier is None:
            return {
                "conditions": [],
                "suggestions": ["Model temporarily unavailable. Try again later."],
                "disclaimer": True
            }
    
    try:
        # Use zero-shot classification to find the most likely conditions
        result = classifier(
            user_input,
            CONDITION_CANDIDATES,
            multi_class=True
        )
        
        # Extract top conditions with scores
        conditions_with_scores = [
            {
                "name": label,
                "confidence": round(score * 100, 1)
            }
            for label, score in zip(result['labels'][:5], result['scores'][:5])
        ]
        
        # Filter conditions with reasonable confidence (>20%)
        conditions = [c for c in conditions_with_scores if c['confidence'] > 15]
        
        # Generate suggestions based on detected symptoms
        suggestions = generate_suggestions(user_input, conditions)
        
        return {
            "conditions": conditions,
            "suggestions": suggestions,
            "disclaimer": True
        }
    except Exception as e:
        # Log the internal error for debugging, but don't expose internals to users
        print(f"Error during symptom analysis: {e}")
        return {
            "conditions": [],
            "suggestions": ["Temporary internal error analyzing symptoms. Please try again later."],
            "disclaimer": True
        }

def generate_suggestions(symptoms_text, conditions):
    """
    Generate actionable suggestions based on symptoms and conditions
    """
    suggestions = []
    
    # Add general advice based on conditions
    if conditions:
        top_condition = conditions[0]['name']
        suggestions.append(f"Based on your symptoms, {top_condition.lower()} is a possibility.")
    
    # Parse symptoms and give specific advice
    common_keywords = ["headache", "fever", "cough", "sore throat", "congestion", "fatigue", "body ache", "nausea"]
    found_symptoms = []
    
    for symptom in common_keywords:
        if symptom.lower() in symptoms_text.lower():
            found_symptoms.append(symptom)
    
    for symptom in found_symptoms[:2]:  # Limit to 2 recommendations
        key = symptom.replace(" ", "_").lower()
        if key in SYMPTOM_REMEDIES:
            suggestions.append(f"For {symptom}: {SYMPTOM_REMEDIES[key]}")
    
    # Add professional advice
    suggestions.append("Please consult a healthcare professional for accurate diagnosis and treatment.")
    suggestions.append("This analysis is not a substitute for professional medical advice.")
    
    return suggestions

@app.route('/')
def index():
    """Render the main chat interface"""
    if 'chat_history' not in session:
        session['chat_history'] = []
    return render_template('index.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    """
    Handle chat requests from the frontend
    """
    try:
        data = request.json
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return jsonify({'error': 'Empty message'}), 400
        
        # Analyze the symptoms
        analysis = analyze_symptoms(user_message)
        
        # Format AI response
        ai_response = format_ai_response(analysis)
        
        # Store in session
        if 'chat_history' not in session:
            session['chat_history'] = []
        
        session['chat_history'].append({
            'timestamp': datetime.now().isoformat(),
            'user': user_message,
            'ai': ai_response,
            'analysis': analysis
        })
        session.modified = True
        
        return jsonify({
            'user_message': user_message,
            'ai_response': ai_response,
            'analysis': analysis
        })
    
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@app.route('/api/history', methods=['GET'])
def get_history():
    """Retrieve chat history"""
    history = session.get('chat_history', [])
    return jsonify({'history': history})

@app.route('/api/clear-history', methods=['POST'])
def clear_history():
    """Clear chat history"""
    session['chat_history'] = []
    session.modified = True
    return jsonify({'success': True})

def format_ai_response(analysis):
    """Format the analysis into a readable response"""
    response = ""
    
    # Add condition information
    if analysis['conditions']:
        response += "**Possible Conditions (based on your symptoms):**\n"
        for condition in analysis['conditions']:
            response += f"• {condition['name'].title()} ({condition['confidence']}% match)\n"
        response += "\n"
    
    # Add suggestions
    if analysis['suggestions']:
        response += "**Recommendations:**\n"
        for suggestion in analysis['suggestions']:
            response += f"• {suggestion}\n"
    
    # Add disclaimer
    if analysis['disclaimer']:
        response += "\n⚠️ **IMPORTANT DISCLAIMER:** This AI analysis is for informational purposes only. "
        response += "It is NOT a medical diagnosis. Always consult qualified healthcare professionals for proper diagnosis and treatment."
    
    return response

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    # Bind to 0.0.0.0 so localhost and other hostnames resolve to the server.
    app.run(debug=True, port=5000, host='0.0.0.0')
