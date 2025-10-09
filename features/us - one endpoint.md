As a user, I want to a unified endpoint, so that I don't need to access many substeps.

# Scenario: Unified Endpoint
1. Given an endpoint named `cloze-deletion`
* When user post text to it
* And posted text with new line separated
** Then chunk into list of text
1. Given the posted text
* When a list of text chunked
** Then convert the word before hint with Cloze-Deletion format for each chunk
1. Given the converted chunks
* When response 
** Then response a cloze-deletion.csv file 
1. Given the multiple text
* When convet the word brefore hint with Cloze-Deletion
** Then we use new cloze index from 1 for each card

# Scenario: Add HTML new line
1. Given the formatted card text
* When we finished conversion
** Then we replace the new line in each card with HTML <br>