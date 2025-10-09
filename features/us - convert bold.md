As a user, I want to mark bold with **, so that it will hightlight in Anki

# Scenario: single bold in question
1. Given the text
* When a marked word exist, like `**fox**`
** Then convert it with HTML format, like `<b>fox</b>`

# Scenario: multiple bold in question
1. Given the text
* When a marked word exist
`Q: What **rule** does a **queue** follow?`
** Then convert it with HTML format
`Q: What <b>rule</b> does a <b>queue</b> follow?`

# Scenario: continued bold in question
1. Given the text
* When a marked word exist
`Q: What does **enqueue (item)** do?`
** Then convert it with HTML format
`Q: What does <b>enqueue (item)</b> do?`

