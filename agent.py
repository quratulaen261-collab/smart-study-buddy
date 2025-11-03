import random

def summarize_text(text):
    """Fake summarizer (offline demo)"""
    lines = text.split(".")
    summary = " ".join(lines[:3]) + "..."
    return f"Summary (simulated): {summary}"

def generate_quiz(text):
    """Fake quiz generator (offline demo)"""
    sample_questions = [
        "1. What is Artificial Intelligence?\n   a) Human\n   b) Machine learning\n   c) Book\n   d) Car",
        "2. What is a subset of AI?\n   a) Machine Learning\n   b) Cooking\n   c) Painting\n   d) Running",
        "3. What is Deep Learning based on?\n   a) Neural Networks\n   b) Simple math\n   c) Textbooks\n   d) Trees",
        "4. Name one application of AI.\n   a) Self-driving cars\n   b) Wooden table\n   c) River\n   d) Pen",
        "5. What is the goal of AI?\n   a) Mimic human intelligence\n   b) Print paper\n   c) Grow plants\n   d) Sleep"
    ]
    return "\n\n".join(random.sample(sample_questions, 3))

def explain_concept(concept):
    """Fake concept explainer (offline demo)"""
    explanations = {
        "ai": "AI stands for Artificial Intelligence — the science of making machines think like humans.",
        "machine learning": "Machine Learning is a way for computers to learn from data and improve over time.",
        "neural network": "A neural network is a system of algorithms that mimics how the human brain works.",
    }
    return explanations.get(concept.lower(), f"'{concept}' means using data and algorithms to make smart decisions.")
