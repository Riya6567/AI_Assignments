import nltk
from nltk.tokenize import word_tokenize
from nltk.util import bigrams
from nltk.probability import ConditionalFreqDist

nltk.download('punkt_tab')
text = "I love machine learning and I love natural language processing"
tokens = word_tokenize(text.lower())
print("Tokens:", tokens)
bigram_model = ConditionalFreqDist(bigrams(tokens))
def predict_next_word(word):
    if word in bigram_model:
        return bigram_model[word].max()
    else:
        return "No prediction"

# Test Prediction
input_word = input("Enter a word to predict the next word: ").lower()
print("Next word after '{}':".format(input_word), predict_next_word(input_word))
