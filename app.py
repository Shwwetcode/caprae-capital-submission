# In app.py

import streamlit as st
import pandas as pd
import time
from scraper import scrape_text_from_url
from ai_analyzer import get_active_model, analyze_company_text
import os
from dotenv import load_dotenv

# --- Page Configuration ---
st.set_page_config(
    page_title="AI Qualification Engine",
    page_icon="🤖",
    layout="wide"
)

# --- App Title and Description ---
st.title("🤖 AI Qualification Engine")
st.markdown("This tool analyzes company websites to generate actionable sales intelligence. Paste URLs below (one per line).")

# --- API Key Loading ---
load_dotenv()
MY_API_KEY = os.getenv("GROQ_API_KEY")

if not MY_API_KEY:
    st.error("API key not found. Please make sure you have a .env file with GROQ_API_KEY='your_key'")
    st.stop()

# --- Caching ---
# This decorator tells Streamlit to cache the output of this function.
# If we call it with the same inputs twice, it will return the stored result instantly.
@st.cache_data
def run_full_analysis(api_key, model_name, url):
    """Cached function to scrape and analyze a single URL."""
    scraped_content = scrape_text_from_url(url)
    if scraped_content:
        ai_result = analyze_company_text(api_key, model_name, url, scraped_content)
        return ai_result
    return None

# --- Main App Logic ---
urls_input = st.text_area("Enter Company URLs (one per line)", height=150, key="urls_input")
company_urls = [url.strip() for url in urls_input.split('\n') if url.strip()]

if st.button("Analyze Companies", type="primary"):
    if not company_urls:
        st.warning("Please enter at least one URL.")
    else:
        st.info("Starting analysis... This may take a moment.")
        
        active_model_name = get_active_model(MY_API_KEY)
        
        if active_model_name:
            all_results = []
            progress_bar = st.progress(0, text="Analyzing...")

            for i, url in enumerate(company_urls):
                result = run_full_analysis(MY_API_KEY, active_model_name, url)
                if result:
                    all_results.append(result)
                else:
                    # Graceful Error Handling for bad URLs
                    st.error(f"Could not analyze URL: {url}. It may be invalid or inaccessible.")
                
                progress_bar.progress((i + 1) / len(company_urls), text=f"Analyzed {url}")

            st.success("Analysis Complete!")
            st.session_state['results'] = all_results # Save results for download

        else:
            st.error("Could not find an active AI model. Please check your API key and connection.")

# --- Display Results and Export Button ---
if 'results' in st.session_state and st.session_state['results']:
    results = st.session_state['results']
    st.subheader("Analysis Results")

    # Data Export Button
    df = pd.DataFrame(results)
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Export Results to CSV",
        data=csv,
        file_name="ai_analysis_results.csv",
        mime="text/csv",
    )
    st.divider()

    # Display results in a clean format
    for result in results:
        st.subheader(result.get("company_name", "N/A"))
        st.markdown(f"**Summary:** {result.get('one_sentence_summary', 'N/A')}")
        st.metric(label="Relevance Score", value=f"{result.get('relevance_score_10', 0)}/10")
        
        with st.expander("View Sales Talking Points"):
            for point in result.get("sales_talking_points", []):
                st.markdown(f"- {point}")
        st.divider()