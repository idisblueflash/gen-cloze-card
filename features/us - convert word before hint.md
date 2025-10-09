As a user, I want to convert the marked text, so that i can get the correct format for Anki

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
