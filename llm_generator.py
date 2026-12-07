
import requests

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "qwen2.5:3b"


def generate_response(prompt):
    if not prompt or not prompt.strip():
        raise ValueError("Prompt cannot be empty")

    payload = {
        "model": MODEL_NAME,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "stream": False
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=300
    )

    response.raise_for_status()

    result = response.json()

    return result["message"]["content"]



if __name__ == "__main__":

    context = """
    During my 15-day internship at Gateway Software
    Solutions as an AI and ML Intern, I contributed
    to the development of machine learning models
    and data-driven solutions.

    I collaborated with the team to design and
    implement predictive models using Python,
    NumPy, Pandas, and Scikit-learn.

    I gained hands-on experience in data
    preprocessing, model training, and
    performance evaluation.
    """

    question = "What was the candidate's monthly salary during the internship?"

    prompt = f"""
    You are a document question-answering assistant.

    Follow these rules strictly:
    1. Answer only using the provided context.
    2. Do not use outside knowledge.
    3. Do not invent information.
    4. If the answer is unavailable in the context,
       respond with:
       "The information is not available in the document."

    Context:
    {context}

    Question:
    {question}

    Answer:
    """

    print("Sending context and question to Qwen...\n")

    answer = generate_response(prompt)

    print("Question:", question)
    print("\nAnswer:")
    print(answer)

