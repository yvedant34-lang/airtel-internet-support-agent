# Architecture

```mermaid
flowchart LR
  C[Caller: web call or phone] --> S[Speech to text<br/>Deepgram nova-3]
  S --> L[LLM<br/>GPT-5.6 Luna]
  L --> V[Text to speech<br/>ElevenLabs v4 Turbo]
  V --> C
  L --> T1[verify_account]
  L --> T2[check_outage]
  L --> T3[run_line_test]
  L --> T4[raise_ticket]
  T1 & T2 & T3 & T4 --> A[(Mesa sandbox API<br/>mock data)]
```

Bolna runs the speech, LLM and tool loop. The model talks. Only the tools supply facts.

## Order of a call
1. Get the 10-digit mobile number, read it back, get a yes.
2. Get the last 4 digits of the account number. `verify_account`. Two tries at most.
3. Data used up? Say so and stop.
4. `check_outage`. Outage? Say the cause and fix time and stop.
5. `run_line_test`. Give the self-fix step and wait.
6. Still down? Read a summary, ask for a clear yes, then `raise_ticket` once.
7. Read the ticket ID one character at a time.

## Guardrails
| Risk | Control | Limit |
|---|---|---|
| Ticket without consent | Summary and question in one turn, clear yes needed | Prompt rule. In production the ticket API should also reject a request with no confirmation |
| Invented facts | Only facts returned by a tool in this call | Prompt rule, checked by the eval set |
| Account data leak | Nothing shared until `verified` is true | Mobile + last 4 is the pack's check. Production needs OTP |
| Tool failure | Fixed failure line, one retry, offer of a human | Handoff depends on Transfer Call being set up |
