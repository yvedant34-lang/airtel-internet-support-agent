# Airtel Internet Support: voice agent

A voice agent for Airtel customers whose internet has stopped. It verifies the caller, finds the cause, gives one fix to try, and raises a ticket only after a clear yes. Built on Bolna for Mesa MRS #4. **Mock data only. Not an Airtel product.**

## How it works
Get number and read it back → `verify_account` → data left? → `check_outage` → `run_line_test` → self-fix → summary and clear yes → `raise_ticket` → read the ID slowly. It stops at the first cause it finds. Diagram: [docs/architecture.md](docs/architecture.md).

| Part | Choice |
|---|---|
| Speech to text | Deepgram nova-3, created with Bolna's Hindi-English setting |
| LLM | GPT-5.6 Luna |
| Text to speech | ElevenLabs v4 Turbo |
| Tools | 4 custom functions on the Mesa sandbox API |

## Try it
**Call it in your browser: https://airtel-support-agent.vercel.app/** ([same page on GitHub Pages](https://yvedant34-lang.github.io/airtel-internet-support-agent/))

Test caller: mobile `9100000204`, last four digits of the **account number** `3388`, "no internet since morning". Your own mobile number will not be found: the sandbox only knows its test callers. The page shows what to say at each step. Up to two calls can run at once.

**Watch the demo (5 min 32 s, with sound): https://airtel-support-agent.vercel.app/demo.mp4**

## What is here
| Path | What |
|---|---|
| [prompt/system_prompt.md](prompt/system_prompt.md) | The live prompt |
| [tools/](tools) | The four tool definitions. The key is a placeholder |
| [evals/](evals) | Eval set, results and the log of failed runs with fixes |
| [deck/](deck) | Pitch deck |
| [one-pager/](one-pager) | One-page summary with the prompt, tool JSON and test log together |
| [docs/defence_sheet.md](docs/defence_sheet.md) | Likely questions and a 60-second demo |
| [scripts/](scripts) | Builds the eval set, the deck and the business case |

## Rebuild it
1. In Bolna, create an agent and paste in `prompt/system_prompt.md`.
2. Add each file in `tools/` as a custom function. Replace `<MESA_CLASS_KEY>` with your class key, in Bolna only.
3. Run the scenarios in `evals/eval_set.csv`.

## Results
**11 of 12 pack scenarios pass, and 8 of 8 added cases.** Test 7 fails: no transfer number is set up. The passes come from several prompt versions; on the final prompt, v18, tests 1, 7, 8 and 12 were rerun. Details: [evals/test_log.md](evals/test_log.md).

Voice latency: median 1.8 s, worst 2.57 s, over 18 turns in 4 web calls on earlier prompts.

## Known gaps
- **Handoff to a person.** Transfer Call needs a phone number and has not been set up or tested. Until then the agent says it cannot connect the call and offers a ticket instead.
- **Unclear short replies.** In one voice call "hmm, maybe" was heard as Hindi, and the agent asked again in Hindi. It did not raise a ticket.
- **Telegram or other notifications.** The pack gives no endpoint, so none was invented.
- **Consent is a prompt rule.** In production the ticket API should also refuse a request with no confirmation.
- **Verification** is mobile plus last four digits, as in the pack. Production needs a one-time code.
- Business numbers are estimates. See `scripts/business_case.py`.

## Keys
No secret key is stored in this repo. The class key and the Bolna API key live only in Bolna. The `pk_` value in `docs/app.js` is a public web-call key: it only starts calls from the two pages above and is capped at 30 calls a day, 5 minutes each.
