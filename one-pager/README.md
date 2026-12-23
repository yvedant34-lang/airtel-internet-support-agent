# Airtel Internet Support: a voice agent for "no internet" calls

**Problem.** Many "no internet" calls have a simple cause: an area outage, data used up or a loose cable. A person still has to verify the caller, check and log each one.

**What it does.** The agent verifies the caller, checks data, outage and line, gives one self-fix step, and raises a ticket only after a clear yes. It speaks English and Hindi.

**Why it is safe.** It says only what a tool returned. It shares nothing before verification. It never raises a ticket without reading a summary and hearing yes.

**Business case (estimates, not Airtel figures).** Base case: about 2.7 lakh "no internet" calls a month. At 50% completed without a human, saving is about Rs 1.26 crore a month, with payback in 1.6 months on an assumed Rs 2 crore setup. Break-even is 16% completion. Workings: `scripts/business_case.py`.

**Ask.** A 4-week pilot in one city. Go if 50% or more of calls finish without a human and without a repeat call in 48 hours.

**Tested.** 11 of 12 pack scenarios pass. Test 7 fails: there is no transfer number yet, so the agent offers a ticket instead. Voice latency: median 1.8 s, worst 2.57 s per turn. Agent cost: about Rs 22 a call (estimate: $0.06 a minute, 4 minutes, Rs 92 a dollar).

**In this folder**
- [system_prompt.md](system_prompt.md): the live prompt, v18
- [tools/](tools): the four tool definitions. The key is a placeholder
- [test_log.md](test_log.md): every result, with failed runs and fixes

**Call it:** https://airtel-support-agent.vercel.app/ | **Watch it:** https://airtel-support-agent.vercel.app/demo.mp4
**Bolna agent ID:** `7cee22a6-d677-4df4-9f49-64d67f6147b5`
