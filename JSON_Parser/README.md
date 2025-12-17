# Question by Gemini to Solve:
The Question is to basically look into the mistral API response and extracting a the content field from it and counting the words in it.

## Question:

# The Mission: "The Manual Parser"
**Your Goal:** Write a Python script that reads a JSON file, extracts specific text, analyzes it, and saves the result.

## The Rules:

* NO AI Generation. Do not ask ChatGPT "Write a script to..."
* Google is Allowed. You can search "python how to read json file" or "python split string".
* Type every line yourself.

## Step 1: The Raw Material
Create a file named data.json on your laptop. Paste this raw dummy response inside it (this mimics a real Mistral API response):

``` json
{
  "id": "chatcmpl-123",
  "object": "chat.completion",
  "created": 1677652288,
  "model": "mistral-medium",
  "choices": [
    {
      "index": 0,
      "message": {
        "role": "assistant",
        "content": "This is the raw output from the AI model. It contains multiple words that need to be counted. Domination requires discipline."
      },
      "finish_reason": "stop"
    }
  ],
  "usage": {
    "prompt_tokens": 10,
    "completion_tokens": 20,
    "total_tokens": 30
  }
}
```

* **Step 2: The Architecture**
Before you code, look at the flow. This is what you are building.

* **Step 3: The Code (Your Job)**
Create parser.py. Write the code to do the following:

* Import the json library.
* Open data.json in read mode ("r").
* Load the data into a variable (using json.load).
* Extract the text inside content (You need to dig: choices -> 0 -> message -> content).
* Count the words in that text (Hint: .split() gives you a list of words, then len() counts them).
* Open a new file result.txt in write mode ("w").
* Write the final number into that file.

# NOTE: Even the README.md file is written without AI 