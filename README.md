# Unilever PLC Financial Analysis — Streamlit Project

**Project:** An Analysis of Revenue, Operating Costs, and Net Profit Trends of Unilever PLC (2023–2025)  
**Course:** Python in Business  
**Instructor:** Shadekul Islam Shovo, Lecturer

## Project contents

```text
Unilever_Streamlit_Project/
├── app.py
├── requirements.txt
├── unilever_financial_dataset.csv
└── README.md
```

## Dashboard features

- Unilever-inspired blue, teal, and green styling
- Project overview, instructor, and group-member information
- Financial KPI cards for the latest year
- Revenue, operating cost, operating profit, net profit, and expense charts
- Operating margin and net profit margin analysis
- Year-wise financial comparison and growth rates
- Dataset table and CSV download
- Research methodology, findings, conclusion, limitations, future research, and reference link

## Calculations used

All monetary amounts are in EUR million.

- **Operating Costs** = Revenue − Operating Profit
- **Operating Margin (%)** = Operating Profit ÷ Revenue × 100
- **Net Profit Margin (%)** = Net Profit ÷ Revenue × 100
- **Year-on-year growth (%)** = (Current-year value ÷ Previous-year value − 1) × 100

The first year (2023) has no growth rate because 2022 data was not supplied. Operating Costs are a derived measure under the project's stated definition. Cost of Sales and Selling & Administrative Expenses are shown separately as supplied; they are not added to calculate Operating Costs.

## Run locally (beginner-friendly)

1. Install Python 3.10 or newer from [python.org](https://www.python.org/downloads/).
2. Extract `Unilever_Streamlit_Project.zip` to a folder on your computer.
3. Open the extracted `Unilever_Streamlit_Project` folder.
4. Open a terminal/Command Prompt in that folder.
   - **Windows:** open the folder in File Explorer, click the address bar, type `cmd`, and press Enter.
   - **Mac:** open Terminal and use `cd` to move into the extracted folder.
5. (Recommended) Create a virtual environment:

   **Windows**
   ```bash
   py -m venv .venv
   .venv\Scripts\activate
   ```

   **Mac/Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

6. Install the libraries:
   ```bash
   pip install -r requirements.txt
   ```
7. Start the app:
   ```bash
   streamlit run app.py
   ```
8. Streamlit should open the dashboard in your browser. If it does not, copy the local URL printed in the terminal (usually `http://localhost:8501`) into your browser.

## Deploy on GitHub and Streamlit Community Cloud

### Part A — Create a GitHub repository

1. Go to [https://github.com](https://github.com/) and sign in (or create an account).
2. Click the **+** icon at the top-right, then choose **New repository**.
3. In **Repository name**, enter `unilever-financial-analysis`.
4. Choose **Public** (recommended for the simplest Community Cloud deployment) or Private if your Streamlit account can access it.
5. Optionally tick **Add a README file**. This project already includes a README, so if you tick this box you may later replace GitHub's README with this project's README.
6. Click **Create repository**.

### Part B — Upload the four project files

1. On the new, empty repository page, click **Add file** → **Upload files**.
2. On your computer, open the extracted `Unilever_Streamlit_Project` folder.
3. Select these **four files** and drag them into GitHub's upload area:
   - `app.py`
   - `requirements.txt`
   - `unilever_financial_dataset.csv`
   - `README.md`
4. Wait for all four filenames to appear in the upload list. Make sure they are at the repository's top level (not inside an extra nested folder).
5. Scroll down to **Commit changes**.
6. Enter a message such as `Add Unilever Streamlit dashboard`.
7. Click **Commit changes**.

Your GitHub repository should now show all four files together on its main page.

### Part C — Deploy using Streamlit Community Cloud

1. Open [https://share.streamlit.io](https://share.streamlit.io/) (or the Streamlit Community Cloud page at [https://streamlit.io/cloud](https://streamlit.io/cloud)).
2. Sign in using GitHub and authorize Streamlit to access the repository if asked.
3. Click **Create app** (the wording may appear as **New app**).
4. Choose **Deploy a public app from GitHub** / **From existing repo**.
5. Select your GitHub account and the repository `unilever-financial-analysis`.
6. For **Branch**, choose `main` (or the branch where you uploaded the files).
7. For **Main file path**, enter exactly:
   ```text
   app.py
   ```
8. Leave the app URL field at its suggested value, or choose an available custom subdomain.
9. Click **Deploy**.
10. Wait while Community Cloud installs the packages listed in `requirements.txt` and starts the app. The first deployment can take a few minutes.
11. When the app opens, copy its public URL and share it with your instructor and group members.

### Part D — Updating your live app

1. Edit the relevant file on your computer.
2. Open the same GitHub repository.
3. Choose **Add file** → **Upload files**, or open a file and use the pencil **Edit** option.
4. Upload/commit the updated file(s) to the same branch.
5. Community Cloud normally detects the new commit and rebuilds the app automatically. Refresh the live app after deployment finishes.

## Troubleshooting

- **`FileNotFoundError` for the CSV:** confirm `app.py` and `unilever_financial_dataset.csv` are in the same top-level folder in GitHub. Do not rename the CSV.
- **Missing module error:** check that `requirements.txt` is in the repository root and contains the listed packages. In Community Cloud, use **Manage app** → **Reboot app** after correcting files.
- **App does not deploy:** open the app's **Manage app** page and inspect the logs. Confirm the main file path is exactly `app.py` and the branch is correct.
- **Changes are not visible:** verify the GitHub commit completed and allow Community Cloud time to rebuild; then refresh the browser.
- **Wrong repository structure:** the repository root should contain `app.py`, `requirements.txt`, `unilever_financial_dataset.csv`, and `README.md` directly.

## Data note

The dashboard uses only the financial figures supplied for this project. It does not create missing financial observations or claim independent verification of the figures. The official Unilever annual reports page is linked in the dashboard for checking source disclosures:

[Unilever Annual Reports and Accounts](https://www.unilever.com/investors/annual-report-and-accounts/)
