As a use, I want to bold my words, so that I can show it in Anki.

# Scenario: Bold word enclosed with ** **
1. Given the text
* When a word enclosed with **, like `**foo**`
** Then convert it as HTML format: `<b>foo</b>`
1. Given the text
* When many words enclosed with **:
`Q: What **rule** does a **queue** follow? `
** Then convert all as HTML format:
`Q: What <b>rule</b> does a <b>queue</b> follow? `
1. Given the text
* When many continued words enclosed with **:
`Q: What does **enqueue (item)** do?  `
** Then convert all as HTML format:
`Q: What does <b>enqueue (item)</b> do?  `
