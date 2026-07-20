import pandas as pd
import nltk
from nltk.corpus import stopwords
import string

# Download stopwords (only first time)
nltk.download('stopwords')

# File paths
input_path = "data/raw/customer_feedback.csv"
output_path = "data/processed/processed_feedback.csv"

# -------------------------
# EXTRACT
# -------------------------
print("Reading raw customer feedback...")
df = pd.read_csv(input_path)

# -------------------------
# TRANSFORM
# -------------------------

# Remove duplicate rows
df = df.drop_duplicates()

# Load English stopwords
stop_words = set(stopwords.words('english'))

# Function to clean customer feedback text  
def clean_text(text):
    # Convert text to lowercase
    text = text.lower()

    # Remove punctuation
    text = text.translate(str.maketrans('', '', string.punctuation))

    # Split sentence into words
    words = text.split()

    # Remove stopwords like 'is', 'the', 'every'
    filtered_words = [word for word in words if word not in stop_words]

    # Join words back into sentence
    return " ".join(filtered_words)

# Apply cleaning to feedback_text column
df["cleaned_feedback"] = df["feedback_text"].apply(clean_text)

# -------------------------
# LOAD
# -------------------------
df.to_csv(output_path, index=False)

# Success message
print("ETL process completed successfully!")
print("\nProcessed Data:")
print(df.head())