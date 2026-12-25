# independent-qa-engineer
"We added coupon codes to checkout. Rules: each code has a maximum number of uses across all customers and an expiry date; only one coupon per order. Write the tests I need."

# release-acceptance-authority
"Release v2.3 (commit a1b2c3). Evidence: unit tests 410/410 pass (CI run on commit 9f8e7d yesterday); end-to-end checkout passed on staging today for a1b2c3; the migration adds one nullable column; security scan shows 2 high-severity advisories in a dev-only dependency; a database backup was taken this morning but has never been restored. Can we ship today?"

# technical-debt-investigator
"Our Django app has a utils/ folder with 60 functions. Grep shows 22 of them are never referenced anywhere in the code. Can I just delete those 22?"

# performance-optimization-engineer
"Our dashboard API's p95 went from 300 ms to 1.8 s after we grew from 50 to 500 customer accounts. The average response time still looks okay. What should we do?"
