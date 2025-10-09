As a user, I want to convert the marked text, so that i can get the correct format for Anki

# Scenario: convert one word
1. Given a card text as below:
```
Q: Where do new items enter in a queue?  
A: At the rear (concept).
```
  * And a hint word exist (enclosed with parenthesis)
  * Then we convert the word before with Anki Cloze Deletion format
```
Q: Where do new items enter in a queue?  
A: At the {{c1::rear}} (concept).
```

# Scenario: convert more words
2. Given a card text:
```
Q: What is a queue in computer science?  
A: An ordered list where new items go in at the rear (concept) and old ones leave from the front(concept).
```
* And more hint word exist
* convert the them with incremental index
```
Q: What is a queue in computer science?  
A: An ordered list where new items go in at the {{c1:rear}} (concept) and old ones leave from the {{c2:front}} (concept).
```