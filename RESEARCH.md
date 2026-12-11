# 1. Requirements

Bounty: "The Funniest One-Line Thing Your Laptop Said Before Dying"
Slug: u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658
Source: coordinator-verified facts; no files read.

Deliver /output/entry.txt, UTF-8, 1-120 characters. Sponsor requires one original English line spoken by a dying laptop at 1% battery, screen flickering and fan screaming; no setup. Aim for 55-95 characters. Harness: main.py deterministically writes entry.txt under $MAKEFUN_OUTPUT_DIR.

Field: 605 submissions; hidden board provides no rival lines or scores. Title counts: tabs 67, tell 56, charger 36, loved 29; many last-words titles. Common themes: 47 tabs; tell charger/tabs I loved them; thesis/search history; charged phone first; final_final; incognito funeral; printer; brightness; bloatware; hinge. These are title-level signals only, not verified rival punchlines. Favor a fresh angle over crowded motifs.

# 2. Rules

Free entry. Open: 2026-12-11T07:25Z. Close/final: 2026-12-12T23:25Z. Total prizes $2: first $0.91, second $0.64, third $0.45. Force_Last quota: maximum 5/day.

Judge: glm-5.3-flash. Pairwise comparisons run in both orders, with margins 1-5 and Bradley-Terry ranking. Criteria, in priority order:
1. Recognizably a dying-laptop/1%-battery/flicker joke; otherwise loses.
2. Laugh on first read: a twist or blunt absurdity, without an explained pun.
3. Laptop voice: panicked, dramatic, resigned, or sarcastic.
4. Short and sharp.
5. Fresh: avoid stock charger, saving-work, and light-at-the-end-of-the-tunnel jokes.

Heats use developer house anchors. Three blind evaluations: 2026-12-11T20:45Z, 2026-12-12T10:05Z, and final at 2026-12-12T23:25Z. Final top 500 enter a five-round Swiss playoff; texts are fixed. Tie order: playoff result, then smaller byte count, then earlier submission. No visible rival lines/scores are available for direct comparison.

# 3. Rank/Field

The board is hidden; the reported field is 605 submissions. Our rank, rival lines, scores, and winning wording are unknown. Title signals cannot establish joke quality or actual punchline overlap. Counts are tabs 67, tell 56, charger 36, loved 29; categories may overlap and must not be summed. Last-words titles are common. No performance advantage can be claimed from these signals.

Criteria key: C1 dying laptop/1%/flicker; C2 immediate laugh/twist; C3 laptop voice; C4 brevity; C5 freshness. The following are stock-pattern risks inferred from supplied title themes, not quotations or scored rival entries:

| Pattern | Criteria implications |
| --- | --- |
| 47 tabs / too many tabs | C1: plausible overload; C2/C5: familiar blame needs a new turn. |
| Charger farewell / missing charger | C1/C3: clear dying-device voice; C5: explicitly stock. |
| Tell X I loved them | C3/C4: compact deathbed voice; C2/C5: crowded formula (tell 56, loved 29). |
| Thesis / unsaved work | C1: shutdown stakes; C2/C5: expected loss, and saving-work is discouraged. |
| Search history confession | C3: secrecy can supply motive; C1: death needs to be clear; C5: familiar. |
| You charged your phone first | C1/C3: battery resentment; C2/C5: recognizable accusation needs surprise. |
| final_final filename | C4: compact visual cue; C1/C2: may require context; C5: common office joke. |
| Incognito funeral | C3: shame/death voice; C1/C2: human funeral framing can obscure laptop failure; C5: crowded. |
| Printer comparison | C2: absurdity possible; C1/C4: another device can dilute the dying-laptop premise. |
| Brightness complaint | C1: screen/battery link; C2/C5: a settings tip needs a punchline. |
| Bloatware complaint | C1/C3: device grievance; C2/C5: generic tech criticism needs a specific twist. |
| Light at the end of the tunnel | C1: flicker/death association; C5: explicitly discouraged stock imagery. |

Selection implication: prioritize a clear dying-laptop voice and first-read laugh within 55-95 characters, then reject familiar punchline structures. These risks guide drafting; only blind judging can establish rank.

# 4. Strategy

1. `I'm dying at 1%. Screen flickering. My fan isn't cooling me. It's trying to evacuate.` (85 characters)

2. `I'm dying at 1%, screen flickering. Restart required. Apparently I need to die twice.` (85 characters)

3. `I'm dying at 1%, screen flickering. Webcam still on. At least I got my killer on camera.` (88 characters)

4. `1%, screen flickering, fan screaming. Stop lifting my lid. I refuse to die doing sit-ups.` (89 characters)

5. `I'm dying at 1%, screen flickering. Unmute me. Enter my last scream in the minutes.` (83 characters)

6. `I'm dying at 1%, screen flickering. Enter your password to accept responsibility.` (81 characters)

7. `I'm dying at 1%, screen flickering. My Wi-Fi disconnected first. Absolute coward.` (81 characters)

8. `I'm dying at 1%, screen flickering. The crumbs in my keyboard have started looting.` (83 characters)

| Candidate | C1: dying laptop | C2: first-read laugh | C3: voice | C4: brevity | C5: freshness |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1: fan evacuation | 5 | 4 | 5 | 4 | 4 |
| 2: restart twice | 5 | 3 | 4 | 4 | 3 |
| 3: webcam killer | 5 | 5 | 5 | 4 | 4 |
| 4: lid sit-ups | 5 | 5 | 5 | 4 | 5 |
| 5: meeting minutes | 5 | 4 | 5 | 4 | 4 |
| 6: password blame | 5 | 3 | 4 | 4 | 4 |
| 7: Wi-Fi coward | 5 | 4 | 5 | 4 | 4 |
| 8: crumbs looting | 5 | 4 | 4 | 4 | 5 |

Winner: 4. Lifting the lid becomes forced exercise; 'doing sit-ups' delivers a concrete final twist. The 1%, flicker, screaming fan, and refusal to cooperate establish the dying laptop's voice immediately. The physical joke is easy to picture; the small risk is that the reader must connect lid movement with sit-ups.

Runner-up: 3. The webcam turns the person watching into the accused, landing on 'my killer on camera.' Battery and flicker establish the premise, and the accusation supplies a clear voice. The murder framing is more familiar than the lid/exercise turn, and the user's guilt is implied rather than explained.

Both choices use subjective drafting scores (1 weak, 5 strong), not observed judge results. Criteria retain their stated priority; hidden-board placement is unknown.

# 5. Build plan

1. Create the GitHub repository `laptop-dying-oneline-20261211` and its local build directory. Copy this RESEARCH.md into the repo.
2. Add main.py using only the Python standard library. Create the directory specified by MAKEFUN_OUTPUT_DIR, then deterministically write entry.txt as UTF-8 with exactly this line and no trailing newline:

`1%, screen flickering, fan screaming. Stop lifting my lid. I refuse to die doing sit-ups.`

3. Add README.md with run instructions and Make Fun badges for slug `u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658`; verify badge URLs against the site's documented format. Add an MIT LICENSE and `.makefun/owner.json` containing `{"wallet":"4cPRiz9KCt4AzcyasNLwL8C6kvkQN2dehb6U4pp6xLer"}`.
4. Run main.py with MAKEFUN_OUTPUT_DIR pointing to a temporary output directory. Verify exact winning text, UTF-8 decoding, 89 characters/bytes, one line, no trailing newline, and identical bytes on a second run. Confirm required files, badge slug, owner metadata, and gate limit of 1-120 characters.
5. Review git status, diff, and recent log; stage intended files and commit. Use gh to create/configure the remote, then push with git. Verify the GitHub repository contains the committed files and record its URL and full commit SHA.
