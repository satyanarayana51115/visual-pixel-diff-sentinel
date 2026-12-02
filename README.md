# 🎯 Visual Pixel-Diff Sentinel

**Zero-LLM Deterministic Visual Regression & Pixel-Diff Auditor** built with **Python, FastAPI, Async Playwright, NumPy, Pillow, Streamlit, and Pytest**.

Eliminates non-deterministic Vision-LLM hallucinations and API token costs by performing exact RGB channel matrix comparisons (`100% deterministic`) to catch CSS layout shifts, clipped CTAs, color contrast regressions, and unintended UI drift in CI/CD pipelines.

---

## 🏗️ Architecture & Tech Stack

* **Target Application (`app/main.py`):** FastAPI server exposing `/ui-v1` (Golden Baseline) and `/ui-v2` (Simulated CSS drift, layout shift, and broken CTA).
* **Deterministic Diff Engine (`app/visual_engine.py`):**
  * Captures fixed-viewport (`420x330`, `device_scale_factor=1`, animations disabled) headless Chromium snapshots via **Async Playwright**.
  * Computes per-pixel max RGB channel delta using **NumPy** matrices and renders crimson/gold bounding-box heatmaps via **Pillow**.
* **Automated QA Suite (`tests/test_visual_diff.py`):** **Pytest** async assertions verifying `0.0%` drift on baseline builds and failing builds exceeding the `0.1%` pixel drift threshold.
* **Interactive Telemetry UI (`demo_showcase.py`):** High-contrast **Streamlit** dashboard displaying side-by-side Baseline, Candidate, and Pixel-Diff Heatmap views.

---

## 📸 Live Audit Results

### 1. Zero-Regression Build (`/ui-v1` vs `/ui-v1`) — `PASS (0.0% Drift)`
![Pass Dashboard](assets/pass_dashboard.png)

### 2. Regressed Build (`/ui-v1` vs `/ui-v2`) — `FAIL (45.562% Drift | 63,149 Changed Pixels)`
![Fail Dashboard](assets/fail_dashboard.png)

### 3. Automated 5-Test Pytest Verification Suite (`5 Passed`)
![Pytest Verification](assets/terminal_pytest_proof.png)

---

## 📂 Project Structure

```text
visual-pixel-diff-sentinel/
├── app/
│   ├── __init__.py
│   ├── main.py                  # FastAPI endpoints (/ui-v1 & /ui-v2)
│   └── visual_engine.py         # Async Playwright + NumPy/Pillow Pixel-Diff engine
├── assets/
│   ├── pass_dashboard.png          # Verified PASS telemetry screenshot
│   ├── fail_dashboard.png          # Detected FAIL regression heatmap screenshot
│   └── terminal_pytest_proof.png   # Pytest 5-test execution proof
├── baselines/                   # Golden reference screenshots
├── diffs/                       # Generated pixel-diff heatmaps
├── tests/
│   ├── __init__.py
│   └── test_visual_diff.py      # Pytest visual regression assertions
├── demo_showcase.py             # Streamlit high-contrast audit dashboard
├── requirements.txt             # Python dependencies
├── pytest.ini                   # Pytest async & warning config
├── .gitignore
├── .gitattributes
└── README.md
```

## 🚀 Quick Start

```bash
# 1. Clone the repository
git clone https://github.com/satyanarayana51115/visual-pixel-diff-sentinel.git
cd visual-pixel-diff-sentinel

# 2. Create & activate virtual environment
python -m venv .venv
.venv\Scripts\activate

# 3. Install dependencies & Chromium
pip install -r requirements.txt
playwright install chromium

# 4. Start FastAPI target server (Terminal 1)
uvicorn app.main:app --reload --port 8000

# 5. Run Pytest 5-test verification suite (Terminal 2)
pytest -v

# 6. Launch Streamlit interactive dashboard
streamlit run demo_showcase.py --server.port 8501

```

## 👨‍💻 Author
**Manepalli Satyanarayana**  
* **GitHub:** https://github.com/satyanarayana51115/visual-pixel-diff-sentinel  
* **Portfolio:** https://satyanarayana51115.github.io/satya-automation-portfolio/
* **LinkedIn:** https://www.linkedin.com/in/satyanarayana51115
*