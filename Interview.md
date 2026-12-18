# ShiftLedger walkthrough

## Thirty seconds
Help shift leads spot tickets described as both finished and unfinished, with original statements beside each decision. Flagged MX-31 where keywords missed the second statement. Hybrid labels matched 4/4 intended states versus 3/4 keywords on the tuned example. One local API call took 3.76 seconds with Llama 3.2. Batch output initially omitted a label, so inference now runs per statement. A misclassified question led to a deterministic question-mark guard. These are development examples, not accuracy estimates.

## One minute
Split ticket IDs from notes. A regex assigns a baseline. For model mode, classify_one builds a LangChain prompt, generate posts to Ollama with a JSON schema, and Pydantic checks the single label. Questions ending in ? bypass the model. Python groups labels by ticket. Only a done and open pair triggers mixed status. Evidence comes directly from input. A later update may legitimately supersede an earlier one.

## Three-minute demonstration
Spend 45 seconds reading the sample aloud and predicting the baseline. Run it and trace the algorithm above for one minute. Compare keyword and model modes, then remove the second line and rerun. Use the remaining time to retrieve the saved JSON and explain one failure case.

## Code map and learning plan
1. Reproduce the example by hand. Read core.py and implement analyze on paper. classify iterates over notes. With N notes and L characters, local grouping takes O(L) time and space plus up to N model calls.
2. Trace main.py from home to page. display recursively renders report dictionaries. submit handles form errors. RequestData validates API input. run computes and inserts a snapshot. history selects by primary key. database opens a connection, creates the table if missing and commits. Move schema.sql to migrations for restricted runtime access.
3. Read test_app.py, break one assumption and write a regression test. Compare ambiguous and negated notes. Review Dockerfile and requirements.txt before reproducing the deployment.
4. Implement a change independently. Track a reviewer-confirmed label separately from model output.

## Resume material
- Built ShiftLedger using Python, FastAPI and MySQL for shift handover audits with LangChain and Llama 3.2.
- Flagged MX-31 where keywords missed the second statement.
- Verified five automated tests including database persistence and error handling.

For KAAR demonstrate SQL persistence. For OASES demonstrate maintenance handovers. For Artizent SE trace validation. For Artizent AI discuss model mistakes and evidence. For HashedIn explain regression testing and deployment boundaries.

## Practice
1. **Who uses this?** Shift supervisors
2. **What is the unit of work?** One submitted snapshot.
3. **Why FastAPI?** Typed requests and interactive API documentation.
4. **Why MySQL?** Durable retrieval across processes.
5. **Why JSON?** Preserve nested reports without many child tables.
6. **When normalize?** When querying across jobs or tickets.
7. **Why a UUID?** Avoid sequential public identifiers.
8. **Is that authentication?** No. Links confer read access.
9. **Why parameter binding?** Keep values separate from SQL.
10. **Why commit?** Persist the insertion.
11. **What if storage fails?** Return 503 without claiming a saved run.
12. **What if the ID is unknown?** 404 for a valid but absent UUID.
13. **What is 422?** The input fails validation.
14. **How is HTML protected?** Escape dynamic strings.
15. **What prevents huge workloads?** 2000 characters plus domain limits.
16. **Can requests repeat?** Yes. Each success creates another snapshot.
17. **How to deduplicate?** Add a unique client idempotency key.
18. **What does the form call?** submit reuses run inside the process.
19. **What do tests persist?** Synthetic reports in the configured database.
20. **Why no JavaScript app?** Server rendering handles the entire workflow.
21. **Why use AI?** Paraphrases may omit all keywords.
22. **Why retain regex?** Cheap reproducible comparison.
23. **Why LangChain?** Compose the prompt and HTTP callable.
24. **What is cached?** Sixteen recent successful model classifications.
25. **How is output constrained?** JSON schema and literal labels.
26. **Can valid labels be wrong?** Yes. Inspect source wording.
27. **How is cost bounded?** Local inference, one active analysis per process and 160 output tokens per call.
28. **Why no vector store?** Each ticket key is explicit.
29. **What happens on failure?** 503 with a keyword retry suggestion.
30. **What should be measured next?** Held-out per-class recall and false alerts.
