
import re


def clean_text(text):

    # Replace multiple spaces with single space
    text = re.sub(r"[ \t]+", " ", text)

    # Replace multiple newlines with a single newline
    text = re.sub(r"\n+", "\n", text)

    # Remove spaces at beginning and end
    text = text.strip()

    return text


if __name__ == "__main__":

    sample_text = """
    Machine Learning


        is a branch of

    Artificial Intelligence.
    """

    cleaned = clean_text(sample_text)

    print("Original Text:")
    print(sample_text)

    print("\nCleaned Text:")
    print(cleaned)
