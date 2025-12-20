import re

def summarizer_agent(text, max_sentences=5):
    if not text or len(text.strip()) == 0:
        return "No readable text found in document."

    text = re.sub(r'\s+', ' ', text)
    sentences = re.split(r'(?<=[.!?]) +', text)
    summary_sentences = sentences[:max_sentences]
    summary = " ".join(summary_sentences)

    return summary
