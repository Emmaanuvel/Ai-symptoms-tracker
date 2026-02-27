"""
Utility functions for the Symptom Analyzer Chatbot
"""

import re
from datetime import datetime


def sanitize_input(text, max_length=500):
    """
    Sanitize and validate user input
    
    Args:
        text (str): User input text
        max_length (int): Maximum allowed length
        
    Returns:
        tuple: (is_valid, sanitized_text, error_message)
    """
    if not text:
        return False, "", "Input cannot be empty"
    
    # Strip whitespace
    text = text.strip()
    
    if len(text) < 3:
        return False, "", "Input too short. Please provide more details."
    
    if len(text) > max_length:
        return False, "", f"Input exceeds maximum length of {max_length} characters"
    
    # Remove special characters but allow basic punctuation
    text = re.sub(r'[<>{}[\]\\|`~!@#$%^&*()+=\'"?/]', '', text)
    
    # Remove multiple spaces
    text = re.sub(r'\s+', ' ', text)
    
    return True, text, None


def format_confidence_score(score):
    """
    Format confidence score as percentage
    
    Args:
        score (float): Score between 0 and 1
        
    Returns:
        str: Formatted percentage string
    """
    percentage = round(score * 100, 1)
    return f"{percentage}%"


def get_severity_level(confidence_scores):
    """
    Calculate severity level based on confidence scores
    
    Args:
        confidence_scores (list): List of confidence scores
        
    Returns:
        str: Severity level (low, medium, high, very_high)
    """
    if not confidence_scores:
        return "unknown"
    
    max_score = max(confidence_scores)
    
    if max_score >= 0.8:
        return "very_high"
    elif max_score >= 0.6:
        return "high"
    elif max_score >= 0.4:
        return "medium"
    else:
        return "low"


def extract_symptoms(text):
    """
    Extract symptoms from user input
    
    Args:
        text (str): User input text
        
    Returns:
        list: List of detected symptoms
    """
    common_symptoms = [
        'headache', 'fever', 'cough', 'sore throat', 'congestion',
        'fatigue', 'body ache', 'nausea', 'vomiting', 'diarrhea',
        'chills', 'runny nose', 'stuffy nose', 'sneezing', 'rash',
        'muscle ache', 'joint pain', 'shortness of breath', 'chest pain',
        'back pain', 'abdominal pain', 'stomach pain', 'dizziness', 'weakness'
    ]
    
    detected = []
    text_lower = text.lower()
    
    for symptom in common_symptoms:
        if symptom in text_lower:
            detected.append(symptom)
    
    return detected


def get_symptom_severity_from_text(text):
    """
    Estimate symptom severity from user description
    
    Args:
        text (str): User input text
        
    Returns:
        str: Estimated severity (mild, moderate, severe)
    """
    text_lower = text.lower()
    
    # Severe indicators
    severe_keywords = ['severe', 'unbearable', 'emergency', 'critical', 
                       'worst', 'excruciating', 'can\'t breathe']
    
    # Moderate indicators
    moderate_keywords = ['bad', 'very', 'significant', 'considerable', 
                         'persistent', 'continuous']
    
    # Mild indicators
    mild_keywords = ['mild', 'slight', 'little bit', 'minor', 'small']
    
    if any(keyword in text_lower for keyword in severe_keywords):
        return "severe"
    elif any(keyword in text_lower for keyword in moderate_keywords):
        return "moderate"
    elif any(keyword in text_lower for keyword in mild_keywords):
        return "mild"
    else:
        return "moderate"  # Default to moderate


def format_response_for_display(conditions, suggestions, disclaimer=True):
    """
    Format analysis response for display in chat
    
    Args:
        conditions (list): List of condition dictionaries
        suggestions (list): List of suggestion strings
        disclaimer (bool): Whether to include disclaimer
        
    Returns:
        str: Formatted response string
    """
    response = ""
    
    if conditions:
        response += "**Possible Conditions:**\n"
        for i, condition in enumerate(conditions, 1):
            name = condition['name'].title()
            confidence = condition['confidence']
            response += f"{i}. {name} ({confidence}% match)\n"
        response += "\n"
    
    if suggestions:
        response += "**Recommendations:**\n"
        for suggestion in suggestions:
            response += f"• {suggestion}\n"
    
    if disclaimer:
        response += "\n⚠️ **DISCLAIMER:** "
        response += "This information is for educational purposes only. "
        response += "Always consult a healthcare professional for proper diagnosis."
    
    return response


def log_interaction(user_input, conditions, timestamp=None):
    """
    Log interaction for analytics
    
    Args:
        user_input (str): User's symptom description
        conditions (list): Detected conditions
        timestamp (datetime): Timestamp of interaction
    """
    if timestamp is None:
        timestamp = datetime.now()
    
    # This could be extended to write to a log file
    log_entry = {
        'timestamp': timestamp.isoformat(),
        'input_length': len(user_input),
        'num_conditions': len(conditions),
        'top_condition': conditions[0]['name'] if conditions else None
    }
    
    return log_entry


def validate_symptoms_text(text):
    """
    Validate if text contains reasonable symptom description
    
    Args:
        text (str): User input
        
    Returns:
        tuple: (is_valid, feedback_message)
    """
    common_words = ['have', 'suffering', 'sick', 'pain', 'ache', 
                    'fever', 'cough', 'tired', 'feeling', 'symptoms']
    
    text_lower = text.lower()
    has_symptom_keywords = any(word in text_lower for word in common_words)
    
    if not has_symptom_keywords:
        return True, "Input received (no common symptom keywords detected)"
    
    return True, "Input validated"
