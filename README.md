
# 🧪 ML Experiment Studio

### Track. Compare. Understand. Improve.

An interactive machine learning experiment management dashboard built with **Python and Streamlit**. Organize experiments, compare model performance, monitor evaluation metrics, and explore results through interactive visualizations—all in one workspace.

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Streamlit-1.68.0-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit">
  <img src="https://img.shields.io/badge/Tests-82%20passing-2EA44F?style=for-the-badge&logo=pytest&logoColor=white" alt="Tests">
  <img src="https://img.shields.io/badge/Coverage-100%25-2EA44F?style=for-the-badge" alt="Coverage">
</p>

---

## ✨ Overview

Machine learning experimentation involves more than training models. Keeping track of configurations, recording evaluation results, comparing approaches, and understanding performance across experiments are equally important.

**ML Experiment Studio** provides a centralized interface for managing this process. It allows users to record experiments, organize results, compare models, and analyze performance trends without relying on scattered spreadsheets or manually maintained records.

The application uses **SQLite** for persistent storage and provides an interactive dashboard with light and dark appearance modes.

## 🚀 Features

| Feature | Description |
|---|---|
| 🏠 **Home Dashboard** | View experiment statistics, recent activity, model accuracy, and recorded loss. |
| 📁 **Experiment Management** | Create, view, edit, delete, and filter experiment records. |
| ⚖️ **Model Comparison** | Compare selected experiments across accuracy, precision, recall, F1-score, loss, and training time. |
| 📈 **Analytics Dashboard** | Explore experiment activity, model and dataset distributions, performance trends, training efficiency, and recorded loss. |
| 🎨 **Light & Dark Themes** | Switch between two appearance modes. |
| 🗄️ **Persistent Storage** | Store experiment records locally using SQLite. |
| 📊 **Interactive Visualizations** | Explore experiment results through Plotly charts. |

## 🖥️ Application Preview

Screenshots will be added here after capturing the final application interface.

<!-- Add application screenshots here once available. -->

## 🧰 Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Streamlit | Interactive web application |
| Pandas | Data manipulation and analysis |
| Plotly | Interactive charts and visualizations |
| SQLite | Local experiment database |
| Pytest | Automated testing |
| Coverage.py | Test coverage measurement |

## 🏗️ Project Architecture

The application is organized into separate modules to keep the interface, experiment operations, data storage, metrics, and visualizations maintainable.

```text
ml-experiment-studio/
│
├── app.py
│
├── pages/
│   ├── 0_Home.py
│   ├── 1_Experiments.py
│   ├── 2_Model_Comparison.py
│   └── 3_Analytics.py
│
├── src/
│   ├── database.py
│   ├── experiments.py
│   ├── metrics.py
│   ├── theme.py
│   └── visualizations.py
│
├── tests/
│   ├── test_database.py
│   ├── test_experiments.py
│   ├── test_metrics.py
│   ├── test_theme.py
│   └── test_visualizations.py
│
├── .streamlit/
│   └── config.toml
│
├── requirements.txt
├── requirements-dev.txt
├── .gitignore
└── README.md
```

### Architecture at a glance

- **Presentation layer — `pages/`:** Contains the four Streamlit application pages.
- **Business logic — `src/experiments.py`:** Handles experiment operations, filtering, and summaries.
- **Data layer — `src/database.py`:** Manages SQLite database initialization and CRUD operations.
- **Metrics — `src/metrics.py`:** Provides metric validation, averages, and best-experiment selection.
- **Visualization — `src/visualizations.py`:** Contains reusable Plotly chart functions.
- **Appearance — `src/theme.py`:** Centralizes theme settings and application styling.
- **Testing — `tests/`:** Tests the application's core modules.

## ⚙️ Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/motaohayam/ml-experiment-studio.git
cd ml-experiment-studio
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**macOS / Linux**

```bash
source .venv/bin/activate
```

**Windows**

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

For the application:

```bash
pip install -r requirements.txt
```

For development and testing:

```bash
pip install -r requirements-dev.txt
```

### 4. Launch the application

```bash
streamlit run app.py
```

Streamlit will provide a local URL where the application can be accessed in your browser.

## 🧪 Testing

The project includes automated tests for its core functionality.

Run the test suite:

```bash
python -m pytest -v
```

Measure test coverage:

```bash
python -m coverage run --source=src -m pytest
python -m coverage report -m
```

### Current test results

| Metric | Result |
|---|---:|
| Total tests | 82 |
| Passing tests | 82 |
| Failed tests | 0 |
| Source-code coverage | 100% |

All tests pass, with **100% statement coverage across the `src/` modules**.

## 📌 Scope

ML Experiment Studio is an experiment tracking and analysis application. It manages recorded experiment information and evaluation results; it does not currently train machine learning models itself.

Experiment results are stored in a local SQLite database. The database is created automatically when the application initializes.

## 🌱 Future Improvements

Potential directions for extending the project include:

- Experiment export and import.
- Additional comparison and reporting options.
- Model artifact management.
- Experiment configuration tracking.
- Integration with machine learning training pipelines.

## 👩‍💻 Author

**Hayam Moutaoukil**

Computer Science & Artificial Intelligence graduate student, interested in machine learning, deep learning, and practical AI applications.

<p align="center">
  <a href="https://github.com/motaohayam">GitHub</a>
  &nbsp;·&nbsp;
  <a href="https://www.linkedin.com/in/hayam-moutaoukil/">LinkedIn</a>
</p>

---

<p align="center">
  <i>Built with curiosity, experimentation, and a love for making AI workflows more organized. ♡</i>
</p>
