# 🎬 Movie Recommendation System

A web-based **Movie Recommendation System** that suggests movies based on the user's preferred genres or previously watched movies. The project combines **genre-based recommendation** with **association rule mining** to provide personalized movie suggestions.

---

## 🎯 Project Objective

With a large number of movies available across different genres, finding something relevant to watch can be difficult. This project aims to simplify movie discovery by recommending movies according to a user's interests and previous viewing choices.

The system provides two recommendation approaches:

* **Genre-Based Recommendation** – recommends movies matching the user's selected genres.
* **Previously Watched Movie Recommendation** – recommends movies based on relationships between movies that users have previously watched.

---

## ✨ Features

### 🎭 Genre-Based Recommendations

Users can select one or more genres such as:

* Action
* Comedy
* Drama
* Horror
* Romance
* Sci-Fi
* Thriller

The system converts movie genres into a **one-hot encoded representation** and compares the user's selected genres with the available movies.

Movies matching more of the selected genres receive higher scores and are returned as recommendations.

### 🍿 Previously Watched Movie Recommendations

Users can enter movies they have already watched.

The system uses pre-generated **association rules** to identify movies that are frequently associated with the selected movies.

Recommendations are ranked using:

* **Confidence**
* **Lift**

The top recommendations are then displayed to the user.

---

## 🧠 Recommendation Techniques

### 1. Genre-Based Recommendation

Movie genres are transformed into binary features using **one-hot encoding**.

For example:

| Movie   | Action | Comedy | Drama | Horror |
| ------- | -----: | -----: | ----: | -----: |
| Movie A |      1 |      0 |     1 |      0 |
| Movie B |      0 |      1 |     1 |      0 |
| Movie C |      1 |      0 |     0 |      1 |

If a user selects **Action + Drama**, the system creates a corresponding preference vector and calculates a matching score for each movie.

Movies with more matching genres receive higher scores.

### 2. Association Rule-Based Recommendation

The second approach uses relationships between previously watched movies.

Association rules follow the general form:

```text
If → Then
```

For example:

```text
If: Movie A
Then: Movie B, Movie C
```

The rules contain measures such as **confidence** and **lift**, which are used to rank the recommendations.

The system selects the strongest available recommendations while avoiding movies that the user has already watched.

---

## 🔄 System Workflow

```text
                 User
                  │
          ┌───────┴────────┐
          │                │
          ▼                ▼
   Select Genres     Enter Watched Movies
          │                │
          ▼                ▼
   One-Hot Encoding   Association Rules
          │                │
          ▼                ▼
    Match Scoring    Confidence + Lift
          │                │
          └───────┬────────┘
                  ▼
          Top Recommendations
                  │
                  ▼
              Web Interface
```

---

## 🏗️ Technology Stack

### Backend

* Python
* Flask

### Data Processing

* Pandas
* NumPy

### Machine Learning / Data Mining

* One-Hot Encoding
* Association Rule Mining
* Confidence
* Lift

### Frontend

* HTML
* CSS
* Jinja2 Templates

---

## 📁 Project Structure

```text
Movie_Recommendation_System/
│
├── static/
│   └── CSS and frontend assets
│
├── templates/
│   ├── index.html
│   └── result.html
│
├── MovieRecommend.ipynb
│   └── Data preprocessing and recommendation analysis
│
├── app.py
│   └── Flask application and recommendation logic
│
├── df_combined3.csv
│   └── Processed movie and genre data
│
├── df2_rules.csv
│   └── Association rules with confidence and lift
│
├── requirements.txt
│   └── Required Python libraries
│
└── Readme.md
    └── Project documentation
```

---

## ⚙️ How It Works

### Step 1 — Data Preparation

Movie information is processed and stored in a cleaned dataset.

The application loads:

```python
df_combined3.csv
```

for movie and genre information and:

```python
df2_rules.csv
```

for previously generated association rules.

### Step 2 — Genre Processing

The application's `clean_genre()` function cleans the genre information and removes duplicate values.

The genres are then converted into a **one-hot encoded matrix**.

### Step 3 — Genre Recommendation

When a user selects genres, the system creates a preference vector.

A matching score is calculated by comparing this vector with the genre representation of every movie.

The highest-scoring movies are selected as recommendations.

### Step 4 — Previous Movie Recommendation

When the user enters previously watched movies, the application searches the association-rule dataset for matching rules.

The system extracts the movies in the **Then** portion of the rules and ranks them using their confidence values.

Movies already watched by the user are excluded.

### Step 5 — Display Results

The Flask application sends the recommendations to the result page, where they are displayed to the user.

---

## 🌐 Web Application

The application is built using **Flask**.

The main routes are:

### `/`

Displays the main recommendation interface and available genres.

### `/result`

Processes the user's input and generates recommendations based on the selected recommendation mode.

---

## 🚀 Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Mukta-Zurange/Movie_Recommendation_System.git

cd Movie_Recommendation_System
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows**

```bash
venv\Scripts\activate
```

**Linux/macOS**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python app.py
```

The application will start at:

```text
http://127.0.0.1:5000/
```

---

## 📊 Example

### Genre Recommendation

**User selects:**

```text
Action, Adventure
```

The system identifies movies containing these genres and ranks them based on the number of matching genres.

### Previously Watched Recommendation

**User enters:**

```text
Movie A, Movie B
```

The system searches the association rules and may return:

```text
Movie C
Movie D
Movie E
```

based on the strength of their learned associations.

---

## 📌 Key Concepts Used

* Recommendation Systems
* Data Preprocessing
* One-Hot Encoding
* Association Rule Mining
* Confidence
* Lift
* Pandas
* NumPy
* Flask
* HTML/CSS
* Jinja2

---

## 🔮 Future Enhancements

Possible improvements include:

* Collaborative filtering based on user ratings
* Content-based recommendations using movie descriptions
* Hybrid recommendation combining multiple approaches
* Movie ratings and popularity
* User accounts and personalized recommendation history
* Integration with a movie API for posters, ratings, and additional movie information
* Improved recommendation evaluation using precision, recall, and ranking metrics

---

## 👩‍💻 Project

**Movie Recommendation System**

A machine-learning/data-mining project demonstrating how user preferences and movie relationships can be used to generate personalized recommendations.
