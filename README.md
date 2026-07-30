\# 🌊 FloodAI - Smart Flood Monitoring System



\## Overview



FloodAI is an AI-powered smart flood monitoring and prediction system that uses Machine Learning and real-time water level monitoring to predict flood risks.



The system analyzes water level data and classifies the risk into three categories:



\- ✅ Safe

\- ⚠️ Warning

\- 🚨 Flood





\#  Features



\##  Real-Time Flood Monitoring



\- Real-time water level monitoring

\- Sensor data integration support

\- Live dashboard visualization

\- Water level history tracking



\---



\## AI-Based Flood Prediction



\- Machine Learning based risk prediction

\- Random Forest classification model

\- Automatic feature engineering

\- Flood risk probability calculation



The model uses:



\- Water Level

\- Rate of Rise

\- Level Change

\- Rolling Average



to predict flood conditions.



\---



\##  Alert System



FloodAI includes an automated alert system that notifies users during dangerous flood conditions.



\### Alert Levels



| Risk Level | Description |

|------------|-------------|

| Safe | Normal water level condition |

| Warning | Increasing water level, user warning generated |

| Flood | Critical water level, emergency alert generated |



\### Alert Features



\- Automatic flood warning emails

\- Flood emergency notifications



\#  User Authentication



The system provides secure user management.



Features:



\- User registration

\- User login

\- Password hashing using bcrypt

\- Session-based authentication

\- Protected dashboard access



\---



\#  Dashboard Features



The monitoring dashboard provides:



\- Current water level

\- Risk status

\- Prediction probability

\- Sensor status

\- Historical water readings

\- Alert history



\# Technologies Used



\## Backend



\- Python

\- Flask

\- PostgreSQL

\- Psycopg2

\- bcrypt



\## Machine Learning



\- Scikit-learn

\- Random Forest Classifier

\- Pandas

\- Joblib



\## Frontend



\- HTML5

\- CSS3

\- JavaScript



\## Communication



\- SMTP Email Service

\- Python Email Integration



\# Installation \& Setup



\## 1. Install Dependencies



pip install -r requirements.txt



\---



\## 2. Database Setup



Install PostgreSQL and create database:



```

flood\_db



\## 3. Run Application



Start Flask server: python backend/app.py



Application will run at: http://127.0.0.1:5000









