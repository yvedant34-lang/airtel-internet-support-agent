# Defence sheet

**In one line:** it finds why the internet is down, gives one fix, and raises a ticket only after a clear yes.

| Likely question | Answer |
|---|---|
| Why a voice agent and not an app? | The caller's internet is down. A phone call still works. |
| What stops it raising tickets nobody asked for? | It reads a summary and asks in the same turn. Only a clear yes counts. Tests 6 and E15 check this. It is a prompt rule, so in production the ticket API should also refuse a request with no confirmation. |
| How do you know it is not making things up? | The tools supply the facts. We read the tool log, not only the transcript. That is how we caught version 1 inventing the last 4 digits before the caller had said them. |
| Why did you change the model? | GPT-5.4 mini kept breaking one rule when we fixed another. GPT-5.6 Luna costs the same per minute and follows the same prompt better. We reran the set after the change. On the final prompt we reran four of the twelve. |
| What happens when a tool fails? | It says it cannot check, does not guess, and offers a person. Tested on a copy with a wrong key, never on the live agent. |
| Can it hand over to a person? | Not yet. There is no transfer number, so test 7 is marked as a fail. The agent gives a summary, says it cannot connect the call and offers a ticket instead. |
| Is mobile plus 4 digits enough? | It is the pack's check, fine for a demo. Production needs a one-time code. |
| Are the savings real? | No. They are estimates from public data and stated assumptions. The pilot replaces them with measured numbers. |
| What is the weakest part? | Handoff, and speech in noisy conditions, which chat tests cannot show. |
| What would you do next? | Set up the transfer, add one-time-code login, then run the pilot. |

## 60-second demo
1. Open the call page and press Start.
2. Number `9100000204`, then "yes", then `3388`, "no internet since morning".
3. Listen for: name and plan, no outage, tighten the green cable.
4. "No, still down." It reads a summary and asks.
5. Say "I am not sure" first. It must ask again. Then say "yes, raise it".
6. It reads the ticket ID slowly. Ask it to repeat the ID: it must be the same one.
