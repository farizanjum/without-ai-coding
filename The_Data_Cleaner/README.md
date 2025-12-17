# Question 2 by Gemini to Solve
This question basically ask you to find the valid and invalid usernames.

## Question:
The Mission: "The Data Cleaner"

**Scenario:** You scraped some data for your app, but it's dirty. Some users didn't enter their names, and some entered names that are just numbers. You need to clean it before sending it to the AI.

**The Setup:**

Create users.json with this dirty data:

```json
{
  "users": [
    {"id": 1, "name": "Fariz", "valid": true},
    {"id": 2, "name": "", "valid": false},
    {"id": 3, "name": "Mistral_User", "valid": true},
    {"id": 4, "name": "12345", "valid": false},
    {"id": 5, "name": "Batman", "valid": true}
  ]
}
```

Write cleaner.py (NO AI):

* Goal: Create a list of names that are NOT empty and NOT numbers.

* The Loop: You must iterate through data['users'].

* The Logic: Use if statements to check the name. (Hint: look up Python's .isdigit() method if you forgot).

* The Output: Print the clean list: ['Fariz', 'Mistral_User', 'Batman'].

**Why this matters: If you don't filter user input like this, a user will enter their name as DROP TABLE users (SQL Injection) or send a 1GB string to crash your Mistral API. Validation is defense.**

# NOTE: Even the README.md file is written without AI 