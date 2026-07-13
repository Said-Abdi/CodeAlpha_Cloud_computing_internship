import json
import random
import nltk
from nltk.stem import PorterStemmer

# Download necessary NLTK resource package
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

stemmer = PorterStemmer()


class Chatbot:
    def __init__(self, intents_file='intents.json'):
        with open(intents_file, 'r') as f:
            self.intents_data = json.load(f)

    def clean_up_sentence(self, sentence):
        # Tokenize and stem words to normalize inputs
        sentence_words = nltk.word_tokenize(sentence.lower())
        return [stemmer.stem(word) for word in sentence_words]

    def get_response(self, user_message):
        user_words = self.clean_up_sentence(user_message)
        best_match_tag = None
        max_matches = 0

        # Simple pattern matching logic across intents
        for intent in self.intents_data['intents']:
            for pattern in intent['patterns']:
                pattern_words = self.clean_up_sentence(pattern)
                # Count matching stemmed words
                matches = sum(
                    1 for word in user_words if word in pattern_words)

                if matches > max_matches:
                    max_matches = matches
                    best_match_tag = intent['tag']

        # Fallback if no patterns match well
        if max_matches == 0:
            return "I'm sorry, I didn't quite catch that. Could you please rephrase or reach out to our team?"

        # Return a random response from the best matching tag
        for intent in self.intents_data['intents']:
            if intent['tag'] == best_match_tag:
                return random.choice(intent['responses'])
