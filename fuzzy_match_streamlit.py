import streamlit as st
import pandas as pd
from thefuzz import fuzz
import io

# Page configuration
st.set_page_config(page_title="Keyword Relevance Tool", layout="wide")


def calculate_relevance(df, kw_col, url_col):
    """Calculates relevance score between keyword and URL."""
    scores = []

    for index, row in df.iterrows():
        # Clean the keyword
        keyword = str(row[kw_col]).lower().replace('[', '').replace(']', '')
        # Clean the URL path
        url = str(row[url_col]).lower()
        path = url.replace("https://www.pitchup.com/", "").replace("/", " ")

        # Calculate fuzzy match score
        score = fuzz.token_set_ratio(keyword, path)
        scores.append(score)

    df['Relevance Score'] = scores
    return df


st.title("🎯 Keyword URL Relevance Scorer")
st.markdown("Upload a CSV file to check how well your keywords match your landing pages.")

# 1. File Uploader
uploaded_file = st.file_report = st.file_uploader("Choose a CSV file", type="csv")

if uploaded_file is not None:
    # Read the CSV
    df = pd.read_csv(uploaded_file)

    st.write("### Data Preview")
    st.dataframe(df.head())

    # 2. Column Selection (in case names vary slightly)
    col1, col2 = st.columns(2)
    with col1:
        kw_col = st.selectbox("Select Keyword Column", df.columns, index=0 if "Keyword" in df.columns else 0)
    with col2:
        url_col = st.selectbox("Select URL Column", df.columns, index=1 if "Final URL" in df.columns else 0)

    # 3. Process Button
    if st.button("Calculate Relevance Scores"):
        with st.spinner('Processing...'):
            result_df = calculate_relevance(df, kw_col, url_col)

            st.success("Analysis Complete!")
            st.dataframe(result_df)

            # 4. Download Result
            csv_buffer = io.StringIO()
            result_df.to_csv(csv_buffer, index=False)
            csv_data = csv_buffer.getvalue()

            st.download_button(
                label="Download Results as CSV",
                data=csv_data,
                file_name="keyword_relevance_results.csv",
                mime="text/csv",
            )