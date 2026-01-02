
# AI-Based Job Recommendation System (Backend)

This repository contains the **backend implementation** of an AI-based Job Recommendation System developed using **Flask** and **MySQL**.  
The system recommends relevant jobs to users by applying a **heuristic-based Best-First Search algorithm**.

---

## 🚀 Features

- RESTful API built using Flask
- MySQL database integration
- Heuristic-based job ranking
- Best-First Search for efficient recommendation
- JSON-based request and response handling
- Modular and scalable backend design

---

## 🧠 Recommendation Logic
Score = 4 × Skill Match
+ 3 × Experience Match
+ 2 × Location Match
+ 1 × Salary Match

  
Jobs with the highest heuristic scores are prioritized using **Best-First Search** and returned as recommendations.

---

## 🛠️ Tech Stack

- **Backend Framework:** Flask (Python)
- **Database:** MySQL
- **Algorithm:** Best-First Search (Heuristic-based)
- **API Format:** REST (JSON)

---

## 📌 API Endpoint

### POST `/recommend`

#### Request Body (JSON):
json
{
  "skills": ["python", "flask"],
  "experience": 2,
  "location": "Bangalore",
  "salary": 600000
}
Responses
{
  "status": "success",
  "count": 5,
  "recommendations": [
    {
      "title": "Python Developer",
      "skills": "python,flask,django",
      "experience": 2,
      "location": "Bangalore",
      "salary": 600000
    }
  ]
}


Each job is evaluated using a weighted heuristic function:

