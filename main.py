"""
Rule-Based Prompt Optimizer
Level 1 NLP Project

This program converts messy prompts into structured prompts
using rule-based NLP.
"""

import nltk
import string

# Download tokenizer if not already installed
nltk.download('punkt')

from nltk.tokenize import word_tokenize


# -----------------------------
# 1. TEXT PREPROCESSING
# -----------------------------

def preprocess_text(text):
    """
    Perform basic NLP preprocessing:
    - lowercase conversion
    - punctuation removal
    - tokenization
    """

    # convert to lowercase
    text = text.lower()

    # remove punctuation
    text = text.translate(str.maketrans('', '', string.punctuation))

    # tokenize text
    tokens = word_tokenize(text)

    return tokens


# -----------------------------
# 2. INTENT DETECTION
# -----------------------------

# keyword -> intent mapping
INTENT_KEYWORDS = {
    "explain": "explanation",
    "describe": "explanation",
    "what": "explanation",

    "list": "listing",
    "examples": "listing",

    "compare": "comparison",
    "difference": "comparison",

    "write": "content_generation",
    "generate": "content_generation",

    "code": "coding",
    "program": "coding",
}


def detect_intent(tokens):
    """
    Detect user intent using keyword matching
    """

    for word in tokens:
        if word in INTENT_KEYWORDS:
            return INTENT_KEYWORDS[word]

    return "general_query"


# -----------------------------
# 3. ROLE SUGGESTION
# -----------------------------

INTENT_ROLE_MAP = {
    "explanation": "teacher",
    "comparison": "analyst",
    "listing": "research assistant",
    "content_generation": "writer",
    "coding": "software engineer",
    "general_query": "AI assistant"
}


def suggest_role(intent):
    """
    Suggest AI role based on intent
    """

    return INTENT_ROLE_MAP.get(intent, "AI assistant")


# -----------------------------
# 4. RESPONSE FORMAT DETECTION
# -----------------------------

FORMAT_KEYWORDS = {
    "simple": "Use simple beginner-friendly explanation.",
    "detailed": "Provide a detailed explanation.",
    "steps": "Provide step-by-step explanation.",
    "examples": "Include examples in the answer."
}


def detect_response_format(tokens):
    """
    Detect preferred response style
    """

    formats = []

    for word in tokens:
        if word in FORMAT_KEYWORDS:
            formats.append(FORMAT_KEYWORDS[word])

    if not formats:
        return "Provide a clear explanation."

    return " ".join(formats)


# -----------------------------
# 5. TASK EXTRACTION
# -----------------------------

def extract_task(tokens):
    """
    Very simple task extraction for demo project
    """

    # Remove helper words
    stop_words = ["tell", "me", "about", "please"]

    filtered = [w for w in tokens if w not in stop_words]

    return "Explain " + " ".join(filtered)


# -----------------------------
# 6. PROMPT FORMATTER
# -----------------------------

def format_prompt(role, task, response_format):
    """
    Convert detected components into structured prompt
    """

    structured_prompt = f"""
ROLE:
Act as a {role}.

TASK:
{task}

RESPONSE FORMAT:
{response_format}
"""

    return structured_prompt


# -----------------------------
# MAIN SYSTEM PIPELINE
# -----------------------------

def optimize_prompt(user_prompt):

    # preprocessing
    tokens = preprocess_text(user_prompt)

    # intent detection
    intent = detect_intent(tokens)

    # role suggestion
    role = suggest_role(intent)

    # response style
    response_format = detect_response_format(tokens)

    # task extraction
    task = extract_task(tokens)

    # final formatted prompt
    structured_prompt = format_prompt(role, task, response_format)

    return structured_prompt


# -----------------------------
# TEST THE SYSTEM
# -----------------------------

if __name__ == "__main__":

    user_prompt = input("Enter your prompt: ")

    result = optimize_prompt(user_prompt)

    print("\nOptimized Prompt:")
    print(result)