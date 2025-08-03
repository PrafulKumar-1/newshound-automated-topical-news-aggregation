import nltk
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import re

nltk.download('stopwords', quiet=True)
nltk.download('punkt', quiet=True)

# Sample news articles (replace with your actual data source)
articles = [
    "Apple unveils new iPhone with advanced features.",
    "New study shows link between exercise and mental health.",
    "Stock market surges after positive economic data.",
    "Google releases updated Android operating system.",
    "Regular physical activity can improve mood and reduce stress.",
    "Tech giants compete in the smartphone market.",
    "Economic growth fuels investor optimism.",
    "Mobile operating systems battle for market share."
]

def preprocess_text(text):
    text = re.sub(r'[^\w\s]', '', text)
    text = text.lower()
    tokens = word_tokenize(text)
    stop_words = set(stopwords.words('english'))
    tokens = [w for w in tokens if not w in stop_words]
    return " ".join(tokens)

# Preprocess the articles
processed_articles = [preprocess_text(article) for article in articles]

# Create TF-IDF vectorizer
vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(processed_articles)

# Determine optimal number of clusters (Elbow Method - simplified)
# In a real application, you would iterate through a range of cluster numbers
# and calculate the within-cluster sum of squares (WCSS) for each.
# Then, plot WCSS against the number of clusters and look for the "elbow"
# point where the rate of decrease in WCSS starts to diminish.
num_clusters = 3 # Chosen based on the sample data and elbow method approximation

# Apply K-Means clustering
kmeans = KMeans(n_clusters=num_clusters, n_init=10, random_state=0)
kmeans.fit(tfidf_matrix)

# Get cluster assignments
clusters = kmeans.labels_

# Print the results
print("News Article Clustering:")
for i in range(num_clusters):
    print(f"\nCluster {i + 1}:")
    for j, article in enumerate(articles):
        if clusters[j] == i:
            print(f"- {article}")