"""Final report content. Edit this file, then run `python -X utf8 report/build_report.py --layout`.

Inline markup: **bold**, *italic*, and citations as [@key] or [@key1,@key2] (numbered automatically,
in order of first citation). Anything in [square brackets] without @ is a placeholder to fill in.

Block types:
  ('h1', text) ('h2', text) ('h3', text)        headings (auto-numbered by the template)
  ('p', text)                                    paragraph (first after a heading is unindented)
  ('list', [items])                              numbered list
  ('figure', [image paths], width_in, caption, alt)   one image, or several side by side
  ('table', caption, col_widths_in, rows)        first row is the header
  ('algorithm', caption, [lines])                pseudocode
"""

META = {
    'title': 'Felt & Fortune: Building a Gamified Blackjack Coach with an AI Coding Agent',
    'short_title': 'Felt & Fortune',
    'subtitle': 'Final Project Report',
    'authors': [('Henry Chambers', '[Course number and name], [Institution], [email]')],
    'abstract': (
        'Felt & Fortune is a web app I built this semester that teaches blackjack from the first hand to advantage '
        'play. I built it with Claude Code, an AI coding agent, between September 14 and November 30, 2026: first as '
        'a toolbox of drills, a simulator, and a results tracker using Claude Sonnet 5.5, then, after I decided to '
        'turn it into a Duolingo-style coach, as a full learning app using Claude Opus 5.5. In this report I walk '
        'through that process: the prompts I wrote, how I directed the agent, which models worked best for which '
        'stage, and the design decisions along the way. I also explain how the finished app works (a placement '
        'survey, five tracks of 191 lessons, nine skill ratings, animated concept lessons, and an on-table coach '
        'walkthrough), how I tested it with 110 automated tests and two user tests, and what I plan to do next.'
    ),
    'ccs': ['Applied computing → Interactive learning environments', 'Software and its engineering → Software development methods',
            'Human-centered computing → Web-based interaction'],
    'keywords': 'AI coding agents, gamification, adaptive learning, prompt-driven development, blackjack',
    'acm_ref': ('Henry Chambers. 2026. Felt & Fortune: Building a Gamified Blackjack Coach with an AI Coding Agent. '
                'Final project report, [Course number and name], [Institution].'),
}

BODY = [
    ('h1', 'Introduction'),
    ('p', 'Blackjack is one of the few casino games where skill changes the long-run result. Basic strategy cuts the '
          'house edge to about half a percent [@baldwin,@wizard], and card counting can shift it to the player [@thorp]. '
          'The skills stack on each other, from card values to the running count, true count, bet sizing, and index '
          'plays [@wong,@schlesinger]. Good free tools already cover each skill [@aptoolbox,@bjtools], but none of '
          'them tells a beginner where to start or an experienced player what to skip.'),
    ('p', 'I set out to build one place that does. Felt & Fortune puts a coach in front of the tools. This report is '
          'as much about *how* I built it as what I built, because almost all of the code was written by Claude Code '
          '[@claudecode], an AI coding agent that I directed in plain English. My contributions are:'),
    ('list', [
        'An account of building a large app by directing an AI agent: my prompts, the models I used, and what worked.',
        'A gamified learning app with placement, five tracks, skill-gated checkpoints, and animated lessons.',
        'An evaluation through automated tests and user testing, and a plan for native apps and a paid tier.',
    ]),

    ('h1', 'Background'),
    ('p', 'Deterding et al. define gamification as game design elements in non-game contexts [@deterding], and Hamari '
          'et al. found mostly positive but context-dependent effects [@hamari]. Language apps personalize review from '
          'practice data [@settles], and tutoring systems estimate what a learner already knows [@corbett]. My planner '
          'follows the rule-based expert-system tradition [@buchanan]. AI coding agents go beyond code completion: '
          'they read a whole project, run commands and tests, and change many files toward a goal stated in natural '
          'language [@claudecode].'),

    ('h1', 'Building with Claude Code'),
    ('h2', 'Timeline'),
    ('p', 'I started on **September 14** by studying AP Toolbox [@aptoolbox]. My first goal was to closely match it, '
          'but its signed-in tools weren’t available to study, and a copy wouldn’t have been my own work. On '
          '**September 21** I pivoted to an original product, Felt & Fortune, with a 1970s editorial look, and '
          'presented it in my proposal. By then I already had a working prototype with strategy and counting drills, '
          'a simulator, a results tracker with shared bankrolls, and community pages. From late September through '
          'November I built out and cleaned up that toolbox [add two or three milestones with rough dates]. On '
          '**November 23** I decided the site needed an intelligent feature and a real front door for beginners, and '
          'I rebuilt it as a Duolingo-style coach. The rest of November went into the coach, five tracks, the '
          'product features, and changes from user testing (Section 6.2).'),
    ('h2', 'Workflow'),
    ('p', 'Every change followed the same loop. I described a goal or a problem in plain words, usually with a '
          'screenshot. Claude Code read the code, researched when it needed to, made a plan, and edited the files. '
          'Then it checked its own work: it ran the test suite, opened the site in a built-in browser to click '
          'through it at phone and desktop sizes, and committed to Git. I tested it on my own phone and laptop and '
          'told it what was still wrong. Three agent features mattered most. **Deep research** sent parallel '
          'research subagents to search the web and write sourced reports; five of them (monetization, competitors, '
          'cosmetics and quests, curriculum, and feature gaps) drove my product decisions, and others gathered real '
          'casino table rules. **Browser testing** caught layout bugs that unit tests can’t, like clipped answers '
          'or overlapping table labels. **Memory** kept my standing decisions, like the report’s page limit, '
          'across sessions.'),
    ('h2', 'Models'),
    ('p', 'I used two models, one for each stage. For the early stages, building and cleaning up the toolbox, I used '
          '**Claude Sonnet 5.5**. It handled focused changes to one tool or page well [add a sentence on what Sonnet '
          'did well]. When I switched to the Duolingo-style redesign, I switched to **Claude Opus 5.5**, because the '
          'work became much larger: rebuilding every page, adding a planner and curriculum, and keeping a Python '
          'strategy engine and its JavaScript copy in agreement on every hand [add your own reason or example]. '
          'From November 23 to 30, Opus 5.5 produced 3,656 agent responses and ran 78 research subagents. For me, '
          'Sonnet was the right fit for incremental work and Opus for whole-app changes and research.'),
    ('h2', 'The prompts that shaped the project'),
    ('p', 'My prompts were long and conversational. They mostly described what I wanted a user to feel, and rarely '
          'named files or code. Table 1 lists the ones from the Opus stage that changed the product most.'),
    ('table', 'Table 1: My prompts that changed the product (excerpts in my own words; dates in local time)', [0.55, 3.0, 2.45], [
        ['Date', 'Prompt (excerpt)', 'Result'],
        ['Nov 23', '“what is the difference between the EV Calculator and the Monte Carlo Simulator” … “lets merge them into one”',
         'The agent found duplicate pages; merged.'],
        ['Nov 23', '“have an AI build a personalized plan … a duolingo type structure … Apple colors and style”',
         'Survey, rule-based planner, lesson path, full redesign.'],
        ['Nov 23', '“go all in on this Duolingo/Apple style … the tools kinda do the same thing … rotatable 3D graphic”',
         'App-first rebuild; single-purpose tools; 3D discard tray.'],
        ['Nov 24', '“we should have like 4 preset tracks … equal large amount of content”', 'Goal-based tracks of equal size.'],
        ['Nov 24', '“build this out into a full real app for ios and andriod … do deep research”',
         'Monetization research; paid tier on its own branch; Capacitor shell.'],
        ['Nov 25', '“the placement test should actually work … do it off of skill rating”',
         'Real placement, Expert Lab, nine skill ratings gating checkpoints.'],
        ['Nov 25', 'My sister’s and brother’s feedback (Section 6.2)',
         'Animated concept intros, plain-language “Why”, multi-select survey.'],
        ['Nov 25', '“the coach should move around on the same table … one step at a time”',
         'On-table coach walkthrough.'],
    ]),
    ('h2', 'What I learned about directing an agent'),
    ('list', [
        '**Describe the experience, not the code.** Passing on that my sister felt “thrown in the deep end” got better fixes than a feature list, because the agent researched the teaching problem behind it.',
        '**Ask for research before big decisions.** I had my own ideas for pricing and locking tools; the research pointed to app-store rules and evidence that changed my plan.',
        '**Show, don’t tell.** A screenshot of a backwards table or clipped answers got an exact fix in one pass.',
        '**Batch, then verify.** Long prompts with many items worked when I checked each one on my phone afterwards. Vague ones (“the table still looks funky”) took two or three rounds.',
        '**Say what must not change.** Phrases like “nothing more nothing less” kept the agent from adding things I didn’t ask for.',
    ]),

    ('h1', 'Design Process'),
    ('p', 'The design went through four stages. **Toolbox (Sep–Nov):** separate drills, a simulator, and a tracker '
          'with a 1970s editorial look. **Coach (Nov 23):** I wanted a front door for beginners. I considered having '
          'a language model write plans or lessons, but it would cost money per user and could get blackjack math '
          'confidently wrong, so I chose a transparent rule-based planner over questions generated by a tested '
          'engine. **App-first (Nov 23–24):** the learning app became the whole site, styled as a fusion of Apple’s '
          'design language [@applehig] and a mobile learning app, with colors deepened to meet WCAG contrast '
          '[@wcag]. I sideloaded an iPhone build, but it felt like a website on a phone, so I paused native work '
          'until the site was done. **Product (Nov 24–25):** research on learning apps led to Energy instead of hard '
          'lesson limits, chips as an earned currency, quests, cosmetics, and a Pro tier. Then user feedback '
          'reshaped the lessons themselves, and research on real casino felts gave every table a printed layout.'),

    ('h1', 'How the Web App Works'),
    ('h2', 'Architecture'),
    ('p', 'A single-page app in plain HTML, CSS, and JavaScript (33 modules) talks to a Python server built only on '
          'the standard library (17 modules), with SQLite for storage and no third-party dependencies. `engine.py` '
          'holds basic strategy, Hi‑Lo counting, 17 index plays, and the Monte Carlo simulator; `bj.js` is a '
          'JavaScript copy that a test checks against it on every hand. The server re-grades every lesson before '
          'awarding XP, and checkpoint answers never leave the server. A Capacitor shell wraps the same code for '
          'iOS and Android.'),
    ('h2', 'Placement and the learning path'),
    ('p', 'Sign-up starts with a survey led by Ace, an original playing-card mascot: experience, goals, struggles '
          '(multi-select), schedule, and real skill checks such as hard 16 against a 10. A rule-based planner assigns '
          'one of five tracks (Smart Player, Strategy Master, Card Counter, Advantage Pro, and a 13-unit Expert Lab; '
          '191 lessons in all) and starts the learner at a level that fits, with a sentence explaining each '
          'decision. Checkpoints unlock by skill rating, not waiting time: nine ratings (hard, soft, and pair '
          'strategy, counting, deck estimation, true count, indices, insurance, and betting) rise with practice, '
          'and each has its own adaptive trainer.'),
    ('h2', 'Lessons that teach before they test'),
    ('p', 'Each new idea opens with a three-part animated intro whose pictures are built from the sentence on '
          'screen, so the animation shows exactly what the text says (Figure 1, left). A worked example hand '
          'follows, then “Your turn.” After any decision, **Why** starts a walkthrough on the same table: Ace walks '
          'to each card, highlights it, and explains the decision in one or two short sentences, with win, tie, and '
          'lose chances from an exact expected-value engine (Figure 1, right). Strategy and deviation charts are '
          'available in regular lessons but hidden in checkpoints.'),
    ('figure', ['figures/concept-intro.jpg', 'figures/why-walkthrough.jpg'], 1.45,
     'Figure 1: Left: an animated concept intro, drawn from the sentence below it. Right: the “Why” walkthrough, with '
     'Ace explaining a decision on the table just played.',
     'Two screenshots. Left: a lesson card titled New idea, with animated cards on green felt above a short explanation. '
     'Right: a blackjack table with Ace the mascot beside it and a speech bubble explaining a play step by step.'),
    ('h2', 'Practice, play, and motivation'),
    ('p', 'The tools include strategy, count, deck-estimation, true-count, and index trainers, a free-play table that '
          'flags mistakes, a Shoe Challenge dealt and graded on the server, Hand Review, strategy charts, a House Edge '
          'Calculator, and a Bankroll Simulator with bet spreads and risk of ruin. Daily Hand, Rush, and Count Storm '
          'are short games, and Casino Floor simulates a full table with chat-bubble players and a turn timer. XP, '
          'streaks, quests with hidden gift rewards, a leaderboard, badges, and cosmetics bought with earned chips '
          'keep people coming back. Questions cost Energy, and three correct in a row earn it back. Pro ($9.99 a '
          'month or $79.99 a year, in test mode) adds unlimited Energy, the advanced tracks, Casino Floor, and a '
          'casino map of real table rules.'),

    ('h1', 'Evaluation'),
    ('h2', 'Automated tests and browser checks'),
    ('p', 'All 110 tests pass. They cover sign-in, the planner and placement (an unproven self-reported level does '
          'not skip ahead), lesson validity, server-side grading (invented or skipped questions are rejected), hidden '
          'checkpoint answers, the economy, quests, and the social features. A parity test compares the JavaScript '
          'and Python engines on every two-card hand, upcard, rule set, and true count from −6 to +8. Every change '
          'was also clicked through in a browser at phone and desktop widths.'),
    ('h2', 'User testing'),
    ('p', 'My proposal planned sessions with five to eight classmates [say whether these ran, and add results if so]. '
          'I ran two informal tests at home. My sister, who knew nothing about blackjack, went from the placement '
          'survey to her first lesson. She didn’t notice the short explanation after each answer, couldn’t follow it '
          'when she did, wanted to pick several answers in the survey, and felt “thrown in the deep end” because she '
          'didn’t understand why the right answers were right. My brother, who knew a little, agreed that new ideas '
          'needed visuals. Their feedback led to the animated intros, worked examples, the plain-language Why '
          'walkthrough, and multi-select survey questions. I haven’t re-tested the new lessons with them yet.'),

    ('h1', 'Discussion'),
    ('h2', 'Challenges and decisions'),
    ('p', 'The hardest parts were not the code. **Scope:** copying an existing tool wasn’t possible or worthwhile, so I '
          'built my own product, and later I had to keep a growing paid version on a separate branch so the school '
          'version stayed stable. **The AI feature:** I chose rules over a language model for cost, correctness, and '
          'explainability. **Teaching beginners:** my sister’s test showed that correct answers aren’t enough; '
          'people need to see why. **Vague feedback:** the table art took several rounds until I gave screenshots '
          'and the agent researched real casino felts.'),
    ('h2', 'Significance and future work'),
    ('p', '[Connect the project to the course objectives here.] This project shows that one person can direct an AI '
          'agent to build a large app, but my role didn’t shrink: deciding what to build, judging it on a real phone, '
          'and bringing in real users were things the agent couldn’t do. Rules and engine-generated questions kept '
          'the content checkable, which matters when the subject involves money and risk. Next I plan to (1) merge '
          'the paid version after grading and connect real billing; (2) build thumb-first native iOS and Android '
          'apps through Capacitor, within app-store rules for 18+ simulated gambling and card-counting content; (3) '
          'add spaced review across days [@settles] and server-dealt practice questions; (4) tune placement on real '
          'learner data; and (5) run a proper usability study of the new lessons.'),

    ('h1', 'Conclusion'),
    ('p', 'Felt & Fortune started as a toolbox and became a coach. Over the semester I learned that working with an AI '
          'agent is its own skill: describe what users feel, ask for research before deciding, show screenshots, '
          'and verify on real devices. Those habits turned my prompts into a working app.'),
]

ACKNOWLEDGMENTS = ('[Confirm wording against the course policy on AI tools:] I built the app, much of its research, '
                   'and drafts of this report with Claude Code (Claude Sonnet 5.5, then Claude Opus 5.5). I set the '
                   'goals and design, tested the work, and am responsible for it. Thanks to my sister and brother '
                   'for testing.')

REFERENCES = {
    'baldwin': 'Roger R. Baldwin, Wilbert E. Cantey, Herbert Maisel, and James P. McDermott. 1956. The optimum strategy in blackjack. *J. Amer. Statist. Assoc.* 51, 275 (1956), 429–439.',
    'wizard': 'Michael Shackleford. 2026. 4-Deck to 8-Deck Blackjack Strategy. Wizard of Odds. Retrieved September 21, 2026 from https://wizardofodds.com/games/blackjack/strategy/4-decks/',
    'thorp': 'Edward O. Thorp. 1966. *Beat the Dealer: A Winning Strategy for the Game of Twenty-One* (rev. ed.). Vintage Books, New York, NY.',
    'wong': 'Stanford Wong. 1994. *Professional Blackjack* (rev. ed.). Pi Yee Press, La Jolla, CA.',
    'schlesinger': 'Don Schlesinger. 2005. *Blackjack Attack: Playing the Pros’ Way* (3rd ed.). RGE Publishing, Oakland, CA.',
    'aptoolbox': 'AP Toolbox. 2026. AP Toolbox. Retrieved September 14, 2026 from https://www.ap-toolbox.com/',
    'bjtools': 'Blackjack.tools. 2026. Blackjack.tools. Retrieved September 21, 2026 from https://blackjack.tools/',
    'claudecode': 'Anthropic. 2026. Claude Code overview. Retrieved November 30, 2026 from https://docs.anthropic.com/en/docs/claude-code/overview',
    'deterding': 'Sebastian Deterding, Dan Dixon, Rilla Khaled, and Lennart Nacke. 2011. From game design elements to gamefulness: defining “gamification”. In *Proceedings of the 15th International Academic MindTrek Conference* (MindTrek ’11). ACM, New York, NY, 9–15. https://doi.org/10.1145/2181037.2181040',
    'hamari': 'Juho Hamari, Jonna Koivisto, and Harri Sarsa. 2014. Does gamification work? A literature review of empirical studies on gamification. In *Proceedings of the 47th Hawaii International Conference on System Sciences* (HICSS ’14). IEEE, 3025–3034. https://doi.org/10.1109/HICSS.2014.377',
    'settles': 'Burr Settles and Brendan Meeder. 2016. A trainable spaced repetition model for language learning. In *Proceedings of the 54th Annual Meeting of the Association for Computational Linguistics* (ACL ’16). ACL, 1848–1858. https://doi.org/10.18653/v1/P16-1174',
    'corbett': 'Albert T. Corbett and John R. Anderson. 1994. Knowledge tracing: modeling the acquisition of procedural knowledge. *User Modeling and User-Adapted Interaction* 4, 4 (1994), 253–278. https://doi.org/10.1007/BF01099821',
    'buchanan': 'Bruce G. Buchanan and Edward H. Shortliffe (Eds.). 1984. *Rule-Based Expert Systems: The MYCIN Experiments of the Stanford Heuristic Programming Project*. Addison-Wesley, Reading, MA.',
    'applehig': 'Apple Inc. 2026. Human Interface Guidelines: Color. Retrieved [date] from https://developer.apple.com/design/human-interface-guidelines/color',
    'wcag': 'World Wide Web Consortium. 2023. Web Content Accessibility Guidelines (WCAG) 2.2. W3C Recommendation. Retrieved [date] from https://www.w3.org/TR/WCAG22/',
}
