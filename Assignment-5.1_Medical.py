# Rule-Based Expert System for Medical Diagnosis

# Knowledge Base (Rules)
rules = {
    "Flu": ["fever", "headache", "fatigue"],
    "Common Cold": ["cough", "sneezing", "sore throat"],
    "COVID-19": ["fever", "cough", "loss of taste"],
    "Migraine": ["headache", "nausea", "sensitivity to light"],
    "Food Poisoning": ["vomiting", "diarrhea", "stomach pain"]
}

# Function to get symptoms from user
def get_symptoms():
    symptoms = set()
    print("\nAnswer with 'yes' or 'no'\n")

    all_symptoms = {
        "fever", "headache", "fatigue", "cough",
        "sneezing", "sore throat", "loss of taste",
        "nausea", "sensitivity to light",
        "vomiting", "diarrhea", "stomach pain"
    }

    for symptom in all_symptoms:
        response = input(f"Do you have {symptom}? ").lower()
        if response == "yes":
            symptoms.add(symptom)

    return symptoms

# Inference Engine
def diagnose(symptoms):
    for disease, disease_symptoms in rules.items():
        if set(disease_symptoms).issubset(symptoms):
            return disease
    return "No disease detected. Please consult a doctor."

# Main Program
def expert_system():
    print("=== Medical Diagnosis Expert System ===")
    patient_symptoms = get_symptoms()
    result = diagnose(patient_symptoms)

    print("\n--- Diagnosis Result ---")
    print("Detected Disease:", result)

# Run the system
expert_system()
