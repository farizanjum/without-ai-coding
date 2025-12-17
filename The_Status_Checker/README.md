# Question 2 by Gemini to Solve
This question basically ask you to find the valid and invalid usernames.

## Question:
The Mission: "The Status Checker"

**Goal:** Write a script that checks if a list of websites is alive or dead. Why: This is literally how "Uptime Monitors" (like Pingdom) work.

The Setup (websites.txt): Create a text file with these URLs (one per line):

```text
https://jsonplaceholder.typicode.com/posts/1
https://this-site-does-not-exist-123.com
https://google.com
https://www.vidhisaarai.in/docs
```

**Your Task (checker.py):**

* Import the requests library.
* Open websites.txt and read the lines into a list. (Hint: .strip() might be needed to remove newlines).
* Loop through each URL.
* Try/Except Block (Crucial):
* Try: Send a requests.get() to the URL.
* If response.status_code == 200: Print "✅ [URL] is Online".
* Else: Print "⚠️ [URL] returned [Status Code]".
* Except: (If the site doesn't exist, Python will crash with a connection error). Catch that error and print "❌ [URL] Failed to Connect".

**This is the hardest one yet. You have to handle Connection Errors. If you don't use try/except, the script will crash on the second URL and never check Google.**

# NOTE: Even the README.md file is written without AI 