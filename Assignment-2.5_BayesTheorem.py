import math
from collections import defaultdict

# Training data
data = [
    ("free money", "spam"),
    ("win money", "spam"),
    ("free win", "spam"),
    ("hello friend", "ham"),
    ("let's meet", "ham"),
    ("hello meet", "ham")
]

# Vocabulary
vocab = set(word for text, _ in data for word in text.split())

# Count documents per class
class_counts = defaultdict(int)
word_counts = defaultdict(lambda: defaultdict(int))

for text, label in data:
    class_counts[label] += 1
    for word in text.split():
        word_counts[label][word] += 1

total_docs = len(data)

# Calculate prior probabilities
priors = {
    label: class_counts[label] / total_docs
    for label in class_counts
}

# Likelihood with Laplace smoothing
def likelihood(word, label):
    return (
        word_counts[label][word] + 1
    ) / (
        sum(word_counts[label].values()) + len(vocab)
    )

# Prediction function
def predict(text):
    words = text.split()
    scores = {}

    for label in class_counts:
        scores[label] = math.log(priors[label])
        for word in words:
            scores[label] += math.log(likelihood(word, label))

    return max(scores, key=scores.get)

# Test classifier
test_sentence = "free money"
print("Prediction:", predict(test_sentence))
