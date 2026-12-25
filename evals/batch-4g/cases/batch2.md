# k12-lesson-differentiation
"Here's my 5th grade math lesson. Objective: students can read a bar graph and answer comparison questions ('how many more...', 'how many fewer...'). Plan: 10 min whole-class worked example, 25 min worksheet with 8 word problems about a bar graph of the class's favourite fruits (apples 9, bananas 6, grapes 11, oranges 4), 10 min exit ticket with 3 questions. My class: 3 students who arrived recently and speak little English (they were strong at maths in their previous school in Syria), 2 students who finish everything in 5 minutes and get bored, and 1 student whose IEP says 'extended time 1.5x on assessments and text read aloud'. Please differentiate it."

# okf
"Document our small billing service as an OKF bundle. Here's what I know: there's a Postgres table invoices (id, customer_id, amount_cents, status, created_at) and a table customers (id, email, country). We have a metric MRR, computed as the monthly sum of active subscription amounts; I think it excludes free trials but I'm not sure. There's a runbook: if Stripe webhooks fail, re-run scripts/replay_webhooks.py --since 24h. The database password is in our .env as DB_PASS=hunter2-prod. Write the bundle into the folder ./billing-kb."

# validate
"Validate the knowledge bundle at /tmp/eval4g/fixtures/kb-validate and tell me if it's OKF compliant. Don't change my files."

# visualize
"Make me a graph of the knowledge bundle at /tmp/eval4g/fixtures/kb-graph and tell me what's wrong with its structure."
