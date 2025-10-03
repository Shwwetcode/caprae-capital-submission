# AI Qualification Engine

This project is a submission for the Caprae Capital Developer Intern pre-work assignment. It is an intelligent lead generation tool that goes beyond simple data scraping to provide deep, actionable business intelligence. The application uses AI to analyze company websites and generates summaries, relevance scores, and sales talking points in a clean, interactive web interface.

## Key Features

-   **🤖 Interactive Web UI:** A user-friendly interface built with Streamlit that allows for easy input and presents results in a clean, readable format.
-   **⚡️ Dynamic AI Model Discovery:** The script is resilient to changes in the AI landscape. It programmatically asks the Groq API for a list of its active models and selects the best one at runtime, preventing errors from decommissioned models.
-   **🧠 Structured AI Analysis:** Transforms unstructured text scraped from websites into a structured JSON object containing:
    -   A one-sentence company summary.
    -   A B2B sales relevance score (1-10).
    -   Actionable sales talking points.
-   **📈 Export to CSV:** Results can be instantly downloaded as a CSV file, allowing for easy integration into sales and marketing workflows.
-   **🚀 Performance Caching:** Implements caching to store results for previously analyzed URLs, providing instant results on subsequent runs and avoiding redundant API calls.
-   **🛡️ Graceful Error Handling:** Provides clear feedback in the UI if a URL is invalid or a website is inaccessible, ensuring a smooth user experience.

## Demo
[ai_analysis_results.pdf](https://github.com/user-attachments/files/22681173/ai_analysis_results.pdf)


Uploading Screen Recording 2025-10-03 at 6.31.35 PM.mov…




## Tech Stack

-   **Language:** Python
-   **Web UI:** Streamlit
-   **AI:** Groq API
-   **Web Scraping:** Requests, BeautifulSoup
-   **Data Handling:** Pandas

## Setup and Installation

Follow these steps to set up and run the project locally.

**1. Clone the Repository:**
```bash
git clone [https://github.com/your-username/your-repo-name.git](https://github.com/your-username/your-repo-name.git)
cd your-repo-name
