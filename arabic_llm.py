"""
Arabic LLM Integration Module
Provides an option to use a pre-trained Arabic language model for intent detection and semantic understanding.
"""

from transformers import pipeline

class ArabicLLM:
    def __init__(self, model_name="CAMeL-Lab/bert-base-arabic-uncased"):
        self.model_name = model_name
        self.pipeline = pipeline("text-classification", model=model_name)

    def classify_intent(self, text):
        """
        Use the LLM to classify user intent from Arabic text.
        Returns top label and score.
        """
        result = self.pipeline(text)
        return result[0]['label'], result[0]['score']

    def semantic_search(self, text, candidates):
        """
        Use the LLM to find the most semantically similar candidate to the input text.
        Returns best match and score.
        """
        scores = [self.pipeline(f"{text} [SEP] {cand}")[0]['score'] for cand in candidates]
        best_idx = scores.index(max(scores))
        return candidates[best_idx], scores[best_idx]

# Example usage:
# llm = ArabicLLM()
# intent, score = llm.classify_intent("عايز بنطلون جينز")
# print(intent, score)
