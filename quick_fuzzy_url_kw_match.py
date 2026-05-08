import pandas as pd
from thefuzz import fuzz


def calculate_relevance(df):
    """
    Calculates relevance score between keyword and URL using thefuzz.
    """
    scores = []

    for index, row in df.iterrows():
        keyword = str(row['Edited KW']).lower().replace('[', '').replace(']', '')
        url = str(row['Final URL']).lower()

        # Extract the path from the URL to avoid matching the domain
        path = url.replace("https://www.pitchup.com/", "").replace("/", " ")

        # Calculate the token set ratio
        score = fuzz.token_set_ratio(keyword, path)
        scores.append(score)

    df['Relevance Score'] = scores
    return df


# 1. Load the data from your CSV file
df = pd.read_csv('/Users/tompool/Downloads/Ads relevancy Analysis - 5 - KW&URL (1).csv')

# 2. Process the relevance
df = calculate_relevance(df)

# 3. View the first few rows of the updated DataFrame
print(df.head())

# 4. Save the updated data to a new CSV file
df.to_csv('/Users/tompool/Downloads/keyword_relevance_output.csv', index=False)