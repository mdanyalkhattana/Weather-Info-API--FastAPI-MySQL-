 
## 🌦️ Weather Info API (FastAPI + MySQL)

A simple **public weather information API** built with **FastAPI**, **SQLAlchemy**, and **OpenWeatherMap API**.
It allows users to fetch live weather data by city name and automatically stores every request in a MySQL database.

---

## 🚀 Features

* 🌍 Fetch live weather data from **OpenWeatherMap**
* 🗂️ Store every weather query in a MySQL database
* 📜 Retrieve past weather search history
* ⚙️ Structured modular project (routers, utils, models)
* 🔒 Environment variable management with `.env`
* 🐍 Built entirely with **FastAPI** and **SQLAlchemy**

---

## 🏗️ Project Structure

```
weather_app/
│
├── main.py
├── routers/
│   └── weather_router.py
├── utils/
│   └── weather_service.py
├── models/
│   └── history_model.py
├── config/
│   └── config.py
├── database.py
├── .env
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/<your-username>/weather_info_api.git
cd weather_info_api
```

### 2️⃣ Create a Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate    # On Windows
source venv/bin/activate # On macOS/Linux
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Setup Environment Variables

Create a `.env` file in the project root:

```bash
# ---- Database ----
DB_USER=root
DB_PASSWORD=yourpassword
DB_HOST=127.0.0.1
DB_PORT=3306
DB_NAME=weather_app
DB_CONNECTION=mysql
DB_DRIVER=pymysql

# ---- OpenWeatherMap API ----
OPENWEATHER_API_KEY=your_openweather_api_key

# ---- Optional (Security/Email placeholders) ----
SECRET_KEY=some_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7
```

> 💡 You can get a free API key from [OpenWeatherMap](https://openweathermap.org/api)

---

## 🧱 Database Setup (MySQL)

### Create Database

```sql
CREATE DATABASE weather_app;
```

### Create Table

```sql
CREATE TABLE weather_history (
    id INT AUTO_INCREMENT PRIMARY KEY,
    city_name VARCHAR(100) NOT NULL,
    temperature FLOAT,
    weather_desc VARCHAR(255),
    humidity INT,
    wind_speed FLOAT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

---

## 🧩 Run the Application

```bash
uvicorn main:app --reload
```

The app will start at:

```
http://127.0.0.1:8000
```

---

## 🔗 API Endpoints

### **1. Get Current Weather**

**GET** `/weather?city={city_name}`
Fetches live weather info from OpenWeatherMap and stores it in your database.

**Example:**

```
GET http://127.0.0.1:8000/weather?city=Lahore
```

**Response:**

```json
{
  "message": "✅ Weather fetched successfully",
  "data": {
    "city_name": "Lahore",
    "temperature": 29.5,
    "weather_desc": "clear sky",
    "humidity": 45,
    "wind_speed": 3.6
  }
}
```

---

### **2. Get Weather History**

**GET** `/weather/history`
Returns all stored weather records from the database.

**Response:**

```json
{
  "count": 3,
  "data": [
    {
      "id": 1,
      "city_name": "Lahore",
      "temperature": 29.5,
      "weather_desc": "clear sky",
      "humidity": 45,
      "wind_speed": 3.6,
      "created_at": "2025-11-02T08:55:00"
    }
  ]
}
```

---

## 🧠 Technologies Used

| Category          | Technology                       |
| ----------------- | -------------------------------- |
| Backend Framework | FastAPI                          |
| ORM               | SQLAlchemy                       |
| Database          | MySQL (XAMPP)                    |
| API               | OpenWeatherMap                   |
| Environment       | python-dotenv, pydantic-settings |
| HTTP Client       | requests                         |
| Server            | Uvicorn                          |

---

## 🧰 Useful Commands

| Command                           | Description                |
| --------------------------------- | -------------------------- |
| `uvicorn main:app --reload`       | Run FastAPI server         |
| `pip install -r requirements.txt` | Install dependencies       |
| `python create_tables.py`         | Create all database tables |
| `deactivate`                      | Exit virtual environment   |

---

## 🧑‍💻 Developer Notes

* You can extend this API by adding:

  * Caching (to reduce API calls)
  * Background cleanup tasks
  * User authentication (JWT)
  * Pagination for `/weather/history`

---

## 📜 License

This project is open-source and free to use under the **MIT License**.

---

## 🌟 Author

**M Danyal**
💻 *Python Developer | FastAPI Learner | Building Backend Projects*

 
