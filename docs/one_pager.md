# Airtel Internet Support: a voice agent for "no internet" calls

**Problem.** Many "no internet" calls have a simple cause: an area outage, data used up or a loose cable. A person still has to verify the caller, check and log each one.

**What it does.** The agent verifies the caller, checks data, outage and line, gives one self-fix step, and raises a ticket only after a clear yes. It speaks English and Hindi.

**Why it is safe.** It says only what a tool returned. It shares nothing before verification. It never raises a ticket without reading a summary and hearing yes.

**Business case (estimates, not Airtel figures).** Base case: about 2.7 lakh "no internet" calls a month. At 50% completed without a human, saving is about Rs 1.26 crore a month, with payback in 1.6 months on an assumed Rs 2 crore setup. Break-even is 16% completion. Workings: `scripts/business_case.py`.

**Ask.** A 4-week pilot in one city. Go if 50% or more of calls finish without a human and without a repeat call in 48 hours.
