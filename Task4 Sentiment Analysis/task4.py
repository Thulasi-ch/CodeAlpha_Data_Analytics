import pandas as pd
from textblob import TextBlob

# Load dataset
import os

file_path = os.path.join(os.path.dirname(__file__), "reviews.csv")
df = pd.read_csv(file_path)


# Function to determine sentiment
def get_sentiment(text):
    polarity = TextBlob(text).sentiment.polarity

    if polarity > 0:
        return "Positive"
    elif polarity < 0:
        return "Negative"
    else:
        return "Neutral"

# Apply sentiment analysis
df["Sentiment"] = df["Review"].apply(get_sentiment)

# Display results
print(df)

# Save output
df.to_csv("sentiment_results.csv", index=False)

print("\nSentiment analysis completed!")