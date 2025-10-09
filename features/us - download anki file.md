As a user, I want to download the .csv file, so that I can import it into my Anki

Scenario: Download .csv file
As a user, I want to download the .csv file, so that i can use it later
1. Given the generated text separated by new line
```
"SuperMemo helps you remember by using {{c1::spaced repetition}}."
"The capital of France is {{c1::Paris}}."
"Water boils at {{c1::100°C}} under {{c2::standard pressure}}."
```
* When a post trigger
** Then provide user a .csv file as response
** And the format like below
```
"Text"
"SuperMemo helps you remember by using {{c1::spaced repetition}}."
"The capital of France is {{c1::Paris}}."
"Water boils at {{c1::100°C}} under {{c2::standard pressure}}."
```