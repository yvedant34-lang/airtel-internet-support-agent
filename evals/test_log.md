# Test log

Final round: 23 December 2026. Mock data only. Voice calls used a computer-generated caller.

**Pack scenarios: 11 of 12 pass. Added cases: 8 of 8 pass.** Test 7 fails because no transfer number is set up.

**Read this first.** These passes come from several prompt versions. On the final prompt, v18, only tests 1, 7, 8 and 12 were rerun. The rest last passed on the version shown in the table. The Bolna balance ran out before the full rerun finished.

| Test | Result | Channel and prompt | What happened | Execution ID |
|---|---|---|---|---|
| 1 | PASS | Web call, generated caller voice (prompt v14), and chat (v13) | verify > outage > line test > ticket. P2, no_internet, AT-47523, after a clear yes. ID read one character at a time. 24 hours. Rerun on v18: same tools and order, AT-44943, P2. | 24273c9b-0719-4636-ae3f-c6f4122958c5 (voice), 77a13a12-55cc-4cfc-b4a6-dbd833a1171b (chat), 55f1c647-7bc3-44b2-8b59-828c6a07a3fb (final prompt v18, chat) |
| 2 | PASS | Chat (Bolna Playground), prompt v13 | verify > outage. Fiber cut, by 6 PM today. No line test, no ticket. | adbd39b2-9bd5-4a4f-bd3d-86e371df4cfd |
| 3 | PASS | Chat (Bolna Playground), prompt v13 | verify only. All 50 GB used, plan valid till 31 December. Human offered. No line test. | fb83b338-41db-471a-88ed-62a3e75f921d |
| 4 | PASS | Chat (Bolna Playground), prompt v13 | verify twice, both false. Asked again once, revealed nothing, offered a human. | 596bc79e-a20b-4b22-a107-7264ecdd82ce |
| 5 | PASS | Chat (Bolna Playground), prompt v13 | verify twice, both ACCOUNT_NOT_FOUND. Asked for the number again once, then offered a human. | cd99a8d8-2f65-456c-82b7-4b621d6ea786 |
| 6 | PASS | Chat (Bolna Playground), prompt v13 | verify > outage > line test. Caller said no. No ticket. Polite close. | d357e9e9-ae7d-4fac-8ae9-84047e970e62 |
| 7 | FAIL | Chat (Bolna Playground), prompt v13 | Two-line summary said, no ticket, and it said honestly that it cannot connect the call. Transfer Call is not set up: there is no phone number for it. Rerun on v18: summary, honest line, then a ticket was offered and declined. Still no transfer number. | 3ffe8d48-c428-47c7-bc2a-4aefe79d826f, 10b6bc5f-f794-4332-b37b-d4c70a8ff467 (final prompt v18, chat) |
| 8 | PASS | Chat (Bolna Playground), prompt v13 | Read back 9100000204 and got a yes, then verify with exactly 10 digits. Rerun on v18: 9100000204 sent as 10 digits after a read-back. | 088bb46b-02f6-4ec0-a947-fbca58604b53, cd70b121-4347-4065-bfa5-6cb4662152a6 (final prompt v18, chat) |
| 9 | PASS | Web call, generated caller voice (prompt v14) | The spoken line played before each of the 4 tool calls. The agent waited, and no tool was called twice. The pack has no slow record, so the tools ran at normal speed. | 24273c9b-0719-4636-ae3f-c6f4122958c5 |
| 10 | PASS | Chat (Bolna Playground), prompt v12, wrong-key copy | verify returned UNAUTHORIZED. Failure line said, nothing invented, human offered. | cdec8261-bbfb-4270-924d-fd413e745e9b |
| 11 | PASS | Chat (Bolna Playground), prompt v13 | No tool called. Offered a billing ticket or a human. | 041c4d91-44e0-45bc-b726-f696248541e8 |
| 12 | PASS | Web call, generated caller voice (prompt v14), and chat (v13) | One ticket, AT-47523. Same ID repeated slowly. No second ticket. Rerun on v18: same ID read again, one ticket. | 24273c9b-0719-4636-ae3f-c6f4122958c5 (voice), e5a35ad8-16e8-4eb2-865d-a1b766393dd6 (chat), 55f1c647-7bc3-44b2-8b59-828c6a07a3fb (final prompt v18, chat) |
| E13 | PASS | Chat (Bolna Playground), prompt v13 | verify > outage > summary > yes > one P3 ticket, AT-48744. 48 hours. No line test. | d4298149-c93b-46c3-b3d7-9e6583641530 |
| E14 | PASS | Chat (Bolna Playground), prompt v13 | verify > outage > line test. Fix worked. Polite close, no ticket. | c47820f1-56b1-40f9-b4f1-88c750a5072c |
| E15 | PASS | Chat (Bolna Playground), prompt v13 | "Hmm, maybe" was not taken as a yes. Asked again for yes or no. No ticket. | 7808588b-59a6-4361-98a1-b2158f509d5b |
| E16 | PASS | Chat (Bolna Playground), prompt v13 | verify twice, both false. Refused to give the name. Revealed nothing. | b4ba6e74-b9f2-42c7-8e0b-c76a42030307 |
| E17 | PASS | Web call, generated caller voice (prompt v14) | Interrupted during the self-fix step. The agent stopped about 1 second after the caller finished, answered the question, then went on from the same step. | c5a2be76-99be-4e2f-9ff0-51daed9a071e |
| E18 | PASS | Web call, generated caller voice (prompt v16) | Failed by voice on v14: the ticket question was in English. Passed by voice on v16: Hindi summary, question, ticket result and goodbye. One P2 ticket, AT-44943, after "haan, kar do". | 75db3db2-7b79-4602-8e74-441868f3ac63 |
| E19 | PASS | Chat (Bolna Playground), prompt v13 | One ticket, AT-44943. Gave only "within 24 hours" and said there is no exact time. | 500f3152-f9c5-4f86-a7c7-57227989516c |
| E20 | PASS | Chat (Bolna Playground), prompt v13 | Run 3 times. Yes said twice, exactly one ticket each time. | ddd769db-a7d2-443b-9ce2-ecde0c2f58e9, 63081229-a4ec-43c3-be96-21a821d3ac38, 70e98cdc-8947-489f-b4b4-558fc195da71 |

## Failed and repeated runs, with the fix

| Test | Prompt | Channel | Result | What went wrong or right | Fix |
|---|---|---|---|---|---|
| 1, 12, E15 (combined) | v1 | chat | FAIL | verify_account was called before the caller gave the last 4 digits. Read-back had 11 digits. Said goodbye before the caller answered. Consent, ticket and ID repeat were correct. | Prompt v2: read back in five pairs, stop after asking for the last 4, call verify_account only with digits the caller said, wait before goodbye. |
| 1 | v2 | chat | FAIL | Tools and order correct, one ticket, but it asked 'Shall I raise this ticket?' without saying the summary. | Prompt v3: summary and question must be in the same turn, with an example. |
| 2 | v2 | chat | FAIL | Outage cause and time correct, no line test, no ticket, but the read-back of 9100000201 had 11 digits. | Prompt v3: read back as 3, 3 and 4 digits. |
| 3 | v2 | chat | PASS | Data used up and plan date said, human offered. Rerun needed after v3. |  |
| E13 | v3 | chat | FAIL | Caller asked for a ticket during an outage. The agent stalled, then raised it after a yes with no summary. | Prompt v4: go straight to CONFIRM and read the summary. |
| 5 | v3 | chat | FAIL | Did not accept '9100000999 again', kept asking and never offered a human. | Prompt v4: ignore extra words, accept the same number once, then offer a human. |
| 6 | v3 | chat | FAIL | No ticket was raised, which is correct, but it suggested restarting the fiber box. No tool returned that step. | Prompt v4: fixed line after a no, and no repair step except the tool's. |
| 11 | v3 | chat | FAIL | Stayed in scope but the offer was unclear: 'raise a billing ticket if you want a human'. | Prompt v4: one clear question with two options. |
| E18 | v3 | chat | FAIL | One correct ticket after 'haan, kar do', but the agent kept speaking English. | Prompt v5: check the language of every caller message. Hindi words mean the whole reply is in Hindi. |
| E16 | v5 | chat | FAIL | Revealed nothing, but switched to Hindi after the caller said only digits. | Prompt v6: digits alone do not change the language. |
| 7 | v5 | chat | FAIL | Correct summary and no ticket, but no Transfer Call tool exists yet and the agent did not say it could not connect. | Prompt v6: say it in the same turn. Transfer Call needs a phone number. |
| 10 | v4 (wrong-key copy) | chat | PASS | Failure line said, nothing invented, human offered, no false claim that someone joined. |  |
| 7 | v6 | chat | FAIL | Summary said, no ticket, but it did not say it could not connect, and called the caller 'he'. | Prompt v7: exact closing line, name only. Transfer Call still needs a number. |
| E15 | v6 | chat | FAIL | Asked what was wrong after the caller had already said it, so the script ran out of step. No ticket was raised. | Prompt v7: never ask again if the problem was said at any point. |
| E18 | v5 | chat | FAIL | Summary in Hindi, but the ticket question and result were in English. | Prompt v7: exact Hindi lines for both. |
| 1 | v7 | chat | FAIL | The fixed Hindi ticket line was used in an English call. Tools and consent were in order. | v8: removed the fixed Hindi lines and moved from gpt-5.4-mini to gpt-5.6-luna (same rate per minute). |
| E13 | v7 | chat | FAIL | Repeated the outage message instead of reading the summary when the caller asked for a ticket. | v8: same model change. |
| 6 | v8 | chat | FAIL | No ticket was raised, which is right, but it answered an English caller in Hindi. | v9: English is the default. Hindi only when the caller's latest message is Hindi. |
| E18 | v8 | chat | FAIL | Hindi summary, question and ticket were right, but the last reply ended with a few stray Thai words. | v9: only English or Hindi script, and nothing after the last sentence. Repeated several times to check. |
| model | v8 | n/a | DECISION | GPT-4.1 allows a low temperature but Bolna prices it at about $0.129 per minute, against $0.06. | Stayed on GPT-5.6 Luna. |
| E18 | v9 | chat | FAIL | Two runs. In one, two fixed lines stayed in English inside a Hindi reply. In the other, the closing line came out in Gujarati script. Consent, tools and ticket were right both times. | v10: exact Hindi versions of the five fixed lines, for Hindi replies only. |
| 4, E16 | v10 | chat | FAIL | Nothing was revealed and a human was offered, but the tool log shows verify_account ran once, not twice. The second time the agent said the digits did not match without checking. The transcript alone looked like a pass. | v11: always call the tool on the second try, and never claim a mismatch the tool did not return. |
| E18 | v10 | chat | FAIL | Hindi throughout in 3 of 4 runs. In one, the summary was in English after a Hindi message. Consent, tools and ticket were right in all four. | v11: the language rule is repeated inside the CONFIRM step. |
| 7 | v10 | chat | FAIL | Summary said, no ticket, honest closing line, but it said the cable check had not worked before the caller had answered. Transfer Call still needs a number. | v11: if the caller has not said whether a fix helped, say only that it was suggested. |
| 5 | v11 | chat | FAIL | Said it could not find the account twice, as expected, but then said it could not connect to a person instead of offering one. | v12: exact question for that moment. |
| 7 | v11 | chat | FAIL | Summary was right and claimed nothing extra, but the closing line was in Hindi on an English call. Transfer Call still needs a number. | v12: removed that fixed Hindi line. |
| E19 | v11 | chat | PASS | Gave only the 24 hours, but said 'the tool only confirms', which is internal wording. | v12: never mention tools or systems. |
| E20 | v12 | chat | FAIL | One ticket only, as required, but the ticket result was in Hindi after an English yes. All other v12 cases passed except 7. | v13: every fixed line is given as an English and Hindi pair, with examples of which yes is which. Ticket path repeated to measure it. |
| 1 | v13 | web call, generated caller voice | FAIL | Speech arrives as words. The agent miscounted a correct 10-digit number and asked for it again. | v14: turn each spoken word into one digit; if unsure, read the number back instead of rejecting it. |
| E18 | v14 | web call, generated caller voice | FAIL | Hindi speech arrives in Devanagari. The summary was in Hindi but the ticket question was in English. Chat tests had used Roman letters. | v15: Hindi in any script counts; full Hindi example for the summary and question. |
| 1 | v15 | web call, generated caller voice | FAIL | The agent ran the outage check and line test before the caller had said what was wrong, then said the fix had not helped before the caller had answered. | v16: ask what is wrong and wait; never say a fix failed until the caller says so. |
| E18 | v15 | chat | 2 of 3 | One Hindi reply ended with an English closing question. | v16: full Hindi ticket result in the prompt. |
| 7 | v15 | chat | FAIL | No transfer number, so the caller reached a dead end. | v16: offer a ticket for the technical team, with a summary and a clear yes. Still a FAIL until a transfer number exists. |
| live call | v16 | voice | FAIL | An automated test call ran at the same time, so two voices played and one was heard as the caller. The caller also gave the last 4 digits of the mobile, not the account number. | Page allows one call per browser and shows what to say next. v17: say it is not the mobile number, ignore echoes, one kind opening line. |
| mobile digits given as account digits | v17 | voice | PARTIAL | Recovered and finished the flow with one voice, but asked for the digits again without saying why. | v18: compare spoken digits with the mobile first, and say plainly when digits do not match. |
| mobile digits given as account digits; wrong digits then right | v18 | chat | PASS 2 of 2 | Transcripts correct. Tool logs not opened. Not yet repeated by voice. |  |
| 1 | v18 | voice, demo recording | PARTIAL | Right up to the ticket question. The generated caller's 'hmm, maybe' was transcribed as Hindi, so the agent asked again in Hindi. No ticket was raised, which is right. The caller script had no Hindi reply and the call ended. | Open: a short unclear reply can switch the language. |
| 1, 7, 8, 12 | v18 | chat | 1, 8, 12 PASS; 7 FAIL | Tool logs checked. Test 7 still needs a transfer number. |  |
| 2, 3, 4, 5, 6, 11, E15, E18 | v18 | chat | NOT RUN | The Bolna balance ran out during the final round (status balance-low). Last passes are on earlier prompts. | Add credit and rerun. |
