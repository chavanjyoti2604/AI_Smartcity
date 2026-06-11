<p align="center">
  <img src="assets/logo.png" alt="AI Smart City Dashboard Logo" width="200">
</p>

<h1 align="center">🏙️ AI Smart City Dashboard</h1>

<p align="center">
AI-Powered Urban Management Platform for Smart Governance, Monitoring, and Citizen Engagement
</p>

---

# 📖 Project Overview

AI Smart City Dashboard is an intelligent city management platform designed to help city authorities monitor urban infrastructure, environmental conditions, and public services in real time.

The platform supports three user roles:

* 👨‍💼 Admin
* 👮 Officer
* 👤 Citizen

The system provides centralized monitoring of:

* Traffic Conditions
* Air Pollution Levels
* Public Utility Services
* Citizen Complaints
* AI-Based Insights and Recommendations

The platform integrates Groq AI APIs and Explainable AI (XAI) to generate transparent, data-driven recommendations for city management.

---

# ✨ Key Features

## 🚦 Traffic Monitoring

* Real-time traffic analysis
* Vehicle count monitoring
* Congestion detection
* Traffic trend visualization

## 🌿 Pollution Analytics

* AQI monitoring
* PM2.5 and PM10 analysis
* CO₂ monitoring
* Noise pollution tracking
* Environmental insights

## 🏢 Public Service Monitoring

* Water supply tracking
* Electricity service monitoring
* Waste management analytics
* Service outage monitoring

## 📢 Citizen Reporting System

* Complaint registration
* Issue tracking
* Status updates
* Resolution management

## 🤖 AI Smart Assistant

* Natural language queries
* Intelligent recommendations
* Traffic management suggestions
* Environmental improvement recommendations

## 🧠 Explainable AI Dashboard

* Transparent AI decisions
* Recommendation reasoning
* Insight explanations
* Data-driven analytics

---

# 🏗️ System Architecture

## Frontend

* HTML5
* CSS3
* JavaScript
* Bootstrap
* Chart.js
* Leaflet.js

## Backend

* Python
* Flask Framework

## Database

* Supabase PostgreSQL

## AI Layer

* Groq API
* Explainable AI (XAI)

### Architecture Flow

```text
Citizen / Officer / Admin
            │
            ▼
Frontend (HTML, CSS, JS, Bootstrap)
            │
            ▼
Flask Backend (Python)
            │
            ▼
Supabase PostgreSQL Database
            │
            ▼
AI Engine (Groq API + XAI)
```

---

# 🛠️ Tech Stack

| Category      | Technologies                       |
| ------------- | ---------------------------------- |
| Frontend      | HTML5, CSS3, JavaScript, Bootstrap |
| Visualization | Chart.js                           |
| Maps          | Leaflet.js                         |
| Backend       | Flask, Python                      |
| Database      | Supabase PostgreSQL                |
| AI Services   | Groq API, Explainable AI           |
| Deployment    | Render                             |
| Tools         | VS Code, GitHub, Postman           |

---

# ❓ Why This Tech Stack?

## Flask

* Lightweight framework
* Fast API development
* Easy AI integration

## Supabase PostgreSQL

* Cloud database
* Secure storage
* Real-time support

## Groq API

* Fast AI inference
* Smart recommendations
* Conversational AI assistant

## Chart.js

* Interactive analytics
* Dynamic visualizations

## Leaflet.js

* Interactive maps
* Geographic monitoring

## Render

* Easy Flask deployment
* Environment variable support
* Continuous deployment

---

# 🔄 API Flow

## General Request Flow

1. User sends request through dashboard.
2. Flask receives the request.
3. Authentication and authorization are validated.
4. Data is fetched from Supabase.
5. AI requests are processed through Groq API.
6. Results are returned to the dashboard.
7. Dashboard updates dynamically.

### Complaint Flow

```text
Citizen
   │
   ▼
Complaint Form
   │
   ▼
Flask API
   │
   ▼
Supabase Database
   │
   ▼
Officer Dashboard
   │
   ▼
Status Update
   │
   ▼
Citizen Notification
```

### AI Query Flow

```text
User Query
    │
    ▼
Flask Backend
    │
    ▼
Groq API
    │
    ▼
AI Response
    │
    ▼
Dashboard
```

---

# 🔐 Authentication & Authorization

## Authentication

* User Registration
* Email & Password Login
* Password Hashing
* Session-Based Authentication

## Role-Based Access Control

### 👤 Citizen

* Register and Login
* Submit Complaints
* Upload Issue Details
* Track Complaint Status
* View Personal Reports
* Use AI Assistant

### 👮 Officer

* Monitor Traffic
* Monitor Pollution
* View Service Issues
* Manage Complaints
* Update Complaint Status
* Access AI Insights

### 👨‍💼 Admin

* Full System Access
* User Management
* Officer Management
* Analytics Dashboard
* API Configuration
* Database Management
* Report Generation

---

# 🗄️ Database Schema

## Users

| Field      |
| ---------- |
| id         |
| name       |
| email      |
| password   |
| role       |
| created_at |

## Traffic Data

| Field            |
| ---------------- |
| id               |
| location         |
| vehicle_count    |
| avg_speed        |
| congestion_level |
| timestamp        |

## Pollution Data

| Field       |
| ----------- |
| id          |
| location    |
| aqi         |
| pm25        |
| pm10        |
| co2         |
| noise_level |
| timestamp   |

## Service Data

| Field         |
| ------------- |
| id            |
| service_name  |
| location      |
| status        |
| response_time |
| issue_count   |
| timestamp     |

## Citizen Reports

| Field       |
| ----------- |
| id          |
| user_id     |
| issue_type  |
| description |
| location    |
| image_url   |
| status      |
| timestamp   |

---

# 🚀 Installation

## Prerequisites

* Python 3.10+
* Flask
* Supabase Account
* Groq API Key
* Git

## Clone Repository

```bash
git clone https://github.com/your-username/ai-smart-city-dashboard.git
```

## Create Virtual Environment

```bash
python -m venv venv
```

## Activate Environment

```bash
venv\Scripts\activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Run Application

```bash
python app.py
```

---

# 🌐 Deployment

## Development Environment

* Local Flask Server
* Supabase Cloud Database

## Production Environment

* Frontend: HTML/CSS/JavaScript
* Backend: Flask
* Database: Supabase PostgreSQL
* AI Services: Groq API
* Hosting: Render

### Deployment Flow

```text
User
 │
 ▼
Render Hosted Flask App
 │
 ▼
Supabase Database
 │
 ▼
Groq AI Services
```

---

# 🚧 Challenges Faced

* Flask and Supabase integration
* Role-based authentication
* Real-time city monitoring
* Groq API integration
* Explainable AI implementation
* Interactive map development
* Large-scale data handling
* Cloud deployment

---

# 🔮 Future Scope

* IoT Sensor Integration
* Predictive Traffic Management
* Smart Parking System
* AI-Based Disaster Prediction
* Emergency Response Management
* Smart Energy Analytics
* Mobile Application
* SMS & Email Notifications
* AI City Planning Recommendations
* Live CCTV Analytics
* Citizen Mobile Reporting
* Advanced Machine Learning Forecasting

---

# 📊 Project Highlights

✅ AI-Powered Smart City Management

✅ Explainable AI Recommendations

✅ Role-Based Access Control

✅ Real-Time Monitoring Dashboard

✅ Interactive Maps & Analytics

✅ Citizen Complaint Management

✅ Cloud Deployment Ready

---

# 👨‍💻 Developer

**Jyoti Chavan**

Python Developer | Flask | AI Integration | Full Stack Development

---

# 📄 License

This project is developed for educational, research, and demonstration purposes.
