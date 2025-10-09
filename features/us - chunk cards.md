As a developer, I want to chunk the input so that i can convert each card.

# Scenario: chunk with empty new line
1. Given card text separated with new line
```
Q: What does the function **Queue()** do?
A: Creates a new empty (adj) queue.

Q: What does **enqueue(item)** do?  
A: Adds(verb) a new item to the rear of the queue.
```
* When process the input text
** Then we response with a list of text
```
["Q: What does the function **Queue()** do?
A: Creates a new empty (adj) queue.",
"Q: What does **enqueue(item)** do?  
A: Adds(verb) a new item to the rear of the queue."]
```
