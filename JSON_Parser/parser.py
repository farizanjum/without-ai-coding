import json

#Loading Data preview to show whether we are using the same data, that we want to use.
with open ("data.json", "r") as f:
    data=f.read()
    Max_Length=100
    preview_json=data[:Max_Length]
    print(f"Here is your data preview:{preview_json}\n")

#Loading the data to read content
    f.seek(0)
    data=json.load(f)
print(f"Loaded Data in dictionary: {data}\n")

#Extracting only content Data from the dictionary
content_extract=(data["choices"][0]["message"]["content"])
print(f"Here is the Content from the data: {content_extract}\n")

#Counting the number of words in the string
count_content=len(content_extract.split())
print(f"Here is the total words in the Content:{count_content}\n")

#create the file result.txt and saving the word count in it
with open("result.txt","w") as file:
    file.write(f"{count_content}")
