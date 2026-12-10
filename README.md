<div align="center">

# 🏠 House Price Prediction

### End-to-end Machine Learning project — from data cleaning to a containerized, cloud-deployed web app

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Render-46E3B7?style=for-the-badge&logo=render&logoColor=white)](https://house-price-pridection-frontend.onrender.com)
[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://www.docker.com/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-Random%20Forest-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)
[![Tests](https://github.com/kartik-lokare/House_Price_Pridection_AI/actions/workflows/tests.yml/badge.svg)](https://github.com/kartik-lokare/House_Price_Pridection_AI/actions)

**[🚀 Try the Live App](https://house-price-pridection-frontend.onrender.com)**

</div>

---

## 📌 Overview

This project predicts the **sale price of a house in Melbourne, Australia** from a handful of property details (rooms, bathrooms, land size, distance from the CBD, postcode and region).

It covers the **complete ML lifecycle**, not just model training:

1. **Data cleaning & feature engineering** on 34,857 real property listings
2. **Model selection & hyperparameter tuning** (Decision Tree, XGBoost, Random Forest)
3. **Serialization** of the best model as a reusable scikit-learn `Pipeline`
4. **REST API** built with FastAPI to serve predictions
5. **Interactive web UI** built with Streamlit
6. **Containerization** with Docker & Docker Compose
7. **Cloud deployment** on Render as two independent services (frontend + backend)

> ⏳ **Note:** The app is hosted on Render's free tier, so the first request after a period of inactivity can take ~30–60 seconds while the services wake up.

---

## ✨ Features

- 🔮 Instant house price prediction through a clean web interface
- ⚡ Decoupled **microservice-style architecture** (UI ↔ REST API)
- 📦 Model stored as a single `Pipeline` (scaling + model) → no train/serve skew
- ✅ Request validation with **Pydantic**
- 🩺 Health-check endpoint (`/health`) for monitoring
- 📖 Auto-generated, interactive API docs (Swagger UI at `/docs`)
- 🐳 One-command local setup using Docker Compose
- ☁️ CI-friendly deployment: push to GitHub → Render builds & deploys

---

## 🏗️ Architecture

```mermaid
flowchart LR
    U([👤 User]) -->|Browser| F[Streamlit Frontend<br/>:8501]
    F -->|POST /predict<br/>JSON| B[FastAPI Backend<br/>:8000]
    B -->|loads at startup| M[(Random Forest<br/>Pipeline .pkl)]
    B -->|predicted_price| F
    F -->|Displays AUD price| U
```

| Service      | Tech                       | Responsibility                                      |
| ------------ | -------------------------- | --------------------------------------------------- |
| **Frontend** | Streamlit, Requests        | Collects user input, calls the API, shows the result |
| **Backend**  | FastAPI, Pydantic, Uvicorn | Validates input, runs the model, returns JSON        |
| **Model**    | scikit-learn               | `MinMaxScaler` → `RandomForestRegressor` pipeline    |

---

## 🧠 Machine Learning Workflow

**Dataset:** Melbourne housing listings — 34,857 rows × 21 columns (27,244 rows with a known price after cleaning).

### 1. Data Cleaning
- Imputed missing numeric values with the column mean
- Dropped rows with no target price
- Converted columns to proper data types and parsed dates

### 2. Feature Engineering
- **Frequency encoding** for high-cardinality columns (`Suburb`, `SellerG`, `CouncilArea`)
- **One-hot encoding** for `Type`, `Method`, `Regionname`
- Extracted `Year`, `Month`, `Day` from the sale date
- **Min-Max scaling** of numeric features

### 3. Feature Selection
- Correlation analysis against the target
- **Recursive Feature Elimination (RFE)** with a Decision Tree to find the most predictive features

**Final model inputs (6 features):**

| Feature                            | Description                                   |
| ---------------------------------- | --------------------------------------------- |
| `Rooms`                            | Number of rooms                               |
| `Bathroom`                         | Number of bathrooms                           |
| `Distance`                         | Distance from the Melbourne CBD (km)          |
| `Postcode`                         | Property postcode                             |
| `Landsize`                         | Land size (m²)                                |
| `Regionname_Southern Metropolitan` | 1 if the property is in Southern Metropolitan |

### 4. Model Comparison

| Model                                | R² Score (test) |
| ------------------------------------ | :-------------: |
| Decision Tree Regressor              |      0.55       |
| XGBoost Regressor                    |      0.19       |
| **Random Forest (in a Pipeline)** ✅ |    **0.71**     |

The **Random Forest pipeline** performed best and was selected for deployment. It was further explored with `RandomizedSearchCV` (5-fold CV).

### 5. Final Performance

| Metric                    | Value           |
| ------------------------- | --------------- |
| **R² Score**              | ~0.71           |
| **Mean Absolute Error**   | ~AUD 201,700    |
| Train / Test split        | 80% / 20% (`random_state=42`) |

> 💡 The model uses only 6 easy-to-collect inputs, so it is intended as a fast price *estimator*, not a replacement for a professional valuation. See [Future Improvements](#-future-improvements).

---

## 🛠️ Tech Stack

| Category            | Tools                                         |
| ------------------- | --------------------------------------------- |
| **Language**        | Python 3.11                                   |
| **Data & ML**       | Pandas, NumPy, scikit-learn, XGBoost, Matplotlib, Seaborn |
| **Backend**         | FastAPI, Uvicorn, Pydantic                    |
| **Frontend**        | Streamlit                                     |
| **DevOps**          | Docker, Docker Compose, Git & GitHub          |
| **Cloud**           | Render                                        |

---

## 📂 Project Structure

```
house-price-prediction/
│
├── backend/
│   ├── main.py                              # FastAPI application
│   ├── best_house_price_pipeline_71.pkl     # Trained model pipeline
│   ├── requirements.txt
│   └── Dockerfile
│
├── frontend/
│   ├── app.py                               # Streamlit UI
│   ├── requirements.txt
│   └── Dockerfile
│
├── notebook/
│   └── House_Price_Pridection.ipynb         # EDA, preprocessing & model training
│
├── data/
│   └── House_Price_Pridection_Dataset.csv   # Source dataset
│
├── docker-compose.yml                       # Run both services locally
├── .gitignore
├── .gitattributes
└── README.md
```

---

## 🚀 Getting Started

### Option 1 — Docker Compose (recommended)

**Prerequisites:** [Docker](https://docs.docker.com/get-docker/) & Docker Compose

```bash
# 1. Clone the repository
git clone https://github.com/kartik-lokare/House_Price_Pridection_AI.git
cd House_Price_Pridection_AI

# 2. Build and start both services
docker compose up --build
```

| Service        | URL                          |
| -------------- | ---------------------------- |
| Streamlit app  | http://localhost:8501        |
| API            | http://localhost:8000        |
| API docs       | http://localhost:8000/docs   |

Stop everything with `docker compose down`.

### Option 2 — Run without Docker

```bash
# Backend
cd backend
python -m venv .venv && source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

```bash
# Frontend (in a new terminal)
cd frontend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

The frontend reads the API address from the `BACKEND_URL` environment variable (default: `http://localhost:8000`).

---

## 🔌 API Reference

### `GET /health`
Checks that the service is up and the model is loaded.

```json
{ "status": "OK", "model_loaded": true }
```

### `POST /predict`
Returns the predicted house price.

**Request body**

```json
{
  "rooms": 3,
  "distance": 5.0,
  "postcode": 3067,
  "landsize": 250,
  "southern_metropolitan": 1,
  "bathroom": 2
}
```

**Response**

```json
{
  "predicted_price": 1250000.0,
  "currency": "AUD"
}
```

**cURL example**

```bash
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"rooms":3,"distance":5.0,"postcode":3067,"landsize":250,"southern_metropolitan":1,"bathroom":2}'
```

> Interactive documentation is available at `/docs` (Swagger UI) when the API is running.

---

## ☁️ Deployment (Render)

The project is deployed as **two separate Docker web services** on [Render](https://render.com), both built directly from this GitHub repository:

| Service      | Root Directory | Runtime | Key Environment Variable             |
| ------------ | -------------- | ------- | ------------------------------------ |
| **Backend**  | `backend`      | Docker  | `PORT` (provided by Render)          |
| **Frontend** | `frontend`     | Docker  | `BACKEND_URL` = public URL of backend |

Every `git push` to the main branch triggers an automatic rebuild and redeploy.

🔗 **Live app:** https://house-price-pridection-frontend.onrender.com

---

## 📸 Screenshots

<!-- Add your screenshots to a /screenshots folder and uncomment the lines below -->
<!--
<p align="center">
  <img src="screenshots/app-home.png" width="45%" alt="Home page">
  <img src="screenshots/app-prediction.png" width="45%" alt="Prediction result">
</p>
-->

---

## 🔮 Future Improvements

- [ ] Add more features (property type, building area, year built, car spaces) to improve accuracy
- [ ] Try gradient boosting models (LightGBM / CatBoost) with proper hyperparameter tuning
- [ ] Add unit tests (`pytest`) and a CI pipeline with GitHub Actions
- [ ] Experiment tracking & model versioning with MLflow
- [ ] Map-based input using latitude/longitude
- [ ] Model monitoring and data-drift detection

---

## 🤝 Contributing

Contributions, issues and feature requests are welcome! Feel free to open an [issue](../../issues) or submit a pull request.

---

## 👤 Author

**Kartik Lokare**

- 💼 LinkedIn: [linkedin.com/in/kartik-lokare](https://www.linkedin.com/in/kartik-lokare)
- 🐙 GitHub: [@kartik-lokare](https://github.com/kartik-lokare)
- 📧 Email: kartiklokare8@gmail.com

---

<div align="center">

⭐ If you found this project useful, please consider giving it a star!

</div>
