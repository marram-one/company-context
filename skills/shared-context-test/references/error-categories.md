# Error categories (Marram model, book chapter 13)

When an agent answers wrongly, the first question is what the answer was based on. A wrong answer is often called a hallucination. That does happen, but in company agents the cause is more often the context the agent worked from. Give each deviation one or more suspected causes from this table, each with its certainty: confirmed, assumption or unknown (vahvistettu, oletus, ei tiedossa). A cause is confirmed only when the user has checked what the agent read.

| Category (EN) | Finnish | What happens | Where the fix starts | How to recognise it |
|---|---|---|---|---|
| Invented information | keksitty tieto | The agent states something with no basis in any source it reads | Limits and checks; permission to say "I don't know" | The claim appears in no file, source or input the agent had |
| Old or garbled information | vanha tai sekaisin mennyt tieto | The agent faithfully uses old material, or material that was misread (broken PDF table) | The folder file and its currency; replace the agent's copy | The output matches an older version or a garbled source |
| Missing policy | puuttuva linjaus | The deciding interpretation is not written anywhere | Writing the policy down (owner, `write-for-agents`) | No file says what the right answer is |
| Silent assumption | hiljainen oletus | The agent fills a gap with its own guess and does not say so | Permission and instruction to answer "I don't know" or hand over | The output is confident where the policy is silent |
| Wrong reference point | väärä vertailukohta | The agent was right, but the reviewer compared it with old guidance and called it an error | The reviewer's own material | The output matches the current policy; the expected answer does not. Report it as a finding about the reference material; the output is OK. |

## Technical causes

Where the user knows, add the technical cause under the category. These are common in practice:

| Technical cause | Finnish | Usually under |
|---|---|---|
| The agent did not read the file | agentti ei lukenut tiedostoa | old or garbled information, silent assumption |
| Retrieval returned an old version | haku palautti vanhan version | old or garbled information |
| The agent's own instruction contradicts the policy | agentin oma ohje on ristiriidassa linjauksen kanssa | old or garbled information |
| Access to the file was blocked | pääsy tiedostoon estyi | silent assumption |
| Integration or connector failed | integraatio ei toiminut | silent assumption |
| The model did not follow a clear instruction | malli ei noudattanut selvää ohjetta | invented information |

Wrong reference point is never recorded as the cause of an agent's deviation. It is shown only in the reference-material column and in the fix list.

Notes:
- "Wrong reference point" is the hardest to notice. When an output disagrees with the expected answer, check the expected answer against the current file before calling the agent wrong.
- Invented information and silent assumption are model behaviour, but the company's own context reduces both: clear limits and permission to answer "I don't know".
- The other three are fixed in the folder, not in a single agent.
