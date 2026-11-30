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
        'Felt & Fortune is a gamified web application that teaches blackjack from the first hand to advantage play. '
        'This report follows how it was made: a working toolbox was turned into a personalized learning app in three '
        'days of directed work with Claude Code, an AI coding agent, running Claude Opus 5.5. The author wrote about '
        'thirty-five plain-language prompts; the agent planned, coded, tested in a browser, and ran deep-research '
        'subagents on competing products. The report describes the prompts that shaped each stage, what worked when '
        'directing the agent, the design decisions, how the finished application works (a placement survey, five '
        'tracks of 191 lessons, nine skill ratings, animated concept lessons, and an on-table coach walkthrough), '
        'its evaluation through 110 automated tests and two informal user tests, and plans for native apps and a '
        'paid tier.'
    ),
    'ccs': ['Applied computing → Interactive learning environments', 'Software and its engineering → Software development methods',
            'Human-centered computing → Web-based interaction'],
    'keywords': 'AI coding agents, gamification, adaptive learning, prompt-driven development, blackjack',
    'acm_ref': ('Henry Chambers. 2026. Felt & Fortune: Building a Gamified Blackjack Coach with an AI Coding Agent. '
                'Final project report, [Course number and name], [Institution].'),
}

BODY = [
    ('h1', 'Introduction'),
    ('p', 'Blackjack is one of the few casino games in which skill changes the long-run result. Basic strategy cuts the '
          'house edge to about half a percent [@baldwin,@wizard], and card counting can shift it to the player [@thorp]. '
          'The skills build on each other, from card values to the running count, true count, bet sizing, and index '
          'plays [@wong,@schlesinger]. Free tools cover each skill [@aptoolbox,@bjtools], but none tells a beginner '
          'where to start.'),
    ('p', 'Felt & Fortune puts a coach in front of the tools. This report is as much about *how* it was built as what '
          'was built: nearly all of the final application was written by an AI coding agent, Claude Code [@claudecode], '
          'directed by the author through plain-language prompts. It contributes:'),
    ('list', [
        'An account of a prompt-driven development process: the prompts used, how the agent was directed, and what worked.',
        'A gamified learning application with placement, five tracks, skill-gated checkpoints, and animated lessons.',
        'An evaluation through automated tests and user testing, and a plan for native apps and a paid tier.',
    ]),

    ('h1', 'Background'),
    ('p', 'Deterding et al. define gamification as game design elements in non-game contexts [@deterding], and Hamari '
          'et al. found mostly positive but context-dependent effects [@hamari]. Language apps personalize review from '
          'practice data [@settles], and tutoring systems estimate what a learner knows [@corbett]; Felt & Fortune’s '
          'planner follows the rule-based expert-system tradition [@buchanan]. AI coding agents differ from code '
          'completion: they read a project, run commands and tests, and change many files toward a goal stated in '
          'natural language [@claudecode].'),

    ('h1', 'Building with Claude Code'),
    ('h2', 'Tools and workflow'),
    ('p', 'The project began on September 14, 2026 as research into existing tools, became an original product on '
          'September 21, and grew into a working toolbox through the fall [describe how the September–November '
          'prototype was built and with which tools]. On November 23 the author opened it in the Claude Code desktop '
          'app, and from then on the agent did the implementation. Every session followed the same loop: the author '
          'described a goal or a problem in plain words, often with a screenshot; the agent read the code, proposed '
          'or made the change, ran the test suite, opened the site in a built-in browser to click through it at phone '
          'and desktop sizes, and committed to Git. The author tested on their own devices and replied with what was '
          'still wrong.'),
    ('p', 'Three agent features mattered most. **Deep research** spawned parallel research subagents that searched '
          'the web and wrote sourced reports; five such reports (monetization, competitors, cosmetics and quests, '
          'curriculum, and feature gaps) drove product decisions, and others gathered real casino table rules. '
          '**Browser testing** let the agent find layout bugs a unit test cannot, such as clipped answers or overlapping '
          'table labels. **Persistent memory** kept standing decisions (the report’s page limit, that paid features '
          'stay on a separate branch) across sessions.'),
    ('h2', 'Models'),
    ('p', 'Every logged turn of the build, 3,656 agent responses and 78 subagent runs between November 23 and 30, ran '
          'on Claude Opus 5.5, the most capable model available. It held the whole code base in view, kept the '
          'Python and JavaScript strategy engines in agreement, and wrote long research reports with sources. No '
          'controlled comparison with other models was run [add any experience with other models here].'),
    ('h2', 'The prompts that shaped the project'),
    ('p', 'About thirty-five prompts drove the build. Most were long, conversational descriptions of what the author '
          'wanted to feel different; few named files or code. Table 1 lists the ones that changed the product.'),
    ('table', 'Table 1: Prompts that changed the product (excerpts, author’s own words; dates in local time)', [0.55, 3.0, 2.45], [
        ['Date', 'Prompt (excerpt)', 'Result'],
        ['Nov 23', '“what is the difference between the EV Calculator and the Monte Carlo Simulator” … “lets merge them”',
         'Audit found duplicate pages; merged.'],
        ['Nov 23', '“have an AI build a personalized plan … a duolingo type structure … Apple colors and style”',
         'Survey, rule-based planner, lesson path, full redesign.'],
        ['Nov 23', '“go all in on this Duolingo/Apple style … the tools kinda do the same thing … rotatable 3D graphic”',
         'App-first rebuild; seven single-purpose tools; 3D discard tray.'],
        ['Nov 24', '“we should have like 4 preset tracks … equal large amount of content”', 'Goal-based tracks of equal size.'],
        ['Nov 24', '“build this out into a full real app for ios and android … do deep research”',
         'Monetization research; paid tier on a separate branch; Capacitor shell.'],
        ['Nov 25', '“the placement test should actually work … do it off of skill rating”',
         'Level-based placement, Expert Lab, nine skill ratings gating checkpoints.'],
        ['Nov 25', 'Feedback from the author’s sister and brother (Section 6.2)',
         'Animated concept intros, plain-language “Why”, multi-select placement.'],
        ['Nov 25', '“the coach should move around on the same table … one step at a time”',
         'On-table coach walkthrough.'],
    ]),
    ('h2', 'What worked when directing the agent'),
    ('list', [
        '**Describe the experience, not the code.** “She felt thrown in the deep end” produced better fixes than a feature list, because the agent researched the underlying teaching problem.',
        '**Ask for research before big decisions.** Pricing, gating, and cosmetics were chosen from sourced reports, not guesses; the agent pushed back when a suggestion conflicted with app-store rules.',
        '**Show, don’t tell.** Screenshots of a backwards table or clipped answers got exact fixes in one pass.',
        '**Batch, then verify.** Long prompts with many items worked when the agent kept a task list and the author checked each item on a phone afterwards; vague items (“the table still looks funky”) took two or three rounds.',
        '**Say what must not change.** “Nothing more nothing less” and “same page same slide” prevented the agent from adding features nobody asked for.',
    ]),

    ('h1', 'Design Process'),
    ('p', 'The design moved through four stages. **Toolbox (Sep–Nov):** separate drills, a simulator, and a tracker with '
          'a 1970s editorial look. **Coach (Nov 23):** the author decided the site needed an intelligent feature and a '
          'front door for beginners. A language model writing plans or lessons was rejected because of cost and the '
          'risk of confidently wrong blackjack math; a transparent rule-based planner over engine-generated questions '
          'was chosen instead, so every answer can be verified. **App-first (Nov 23–24):** the learning app became the '
          'whole site, styled as a fusion of Apple’s design language [@applehig] and a mobile learning app, with colors '
          'deepened to meet WCAG contrast [@wcag]. A sideloaded iPhone build ran “like i was visiting a website,” so '
          'native work was paused until the site was finished. **Product (Nov 24–25):** research on gamified apps led '
          'to Energy instead of hard lesson limits, chips as an earned currency, quests, cosmetics, and a Pro tier. '
          'Then user feedback reshaped the lessons themselves (Section 6.2), and research on real casino felts '
          'produced a printed table layout used on every table in the site.'),

    ('h1', 'How the Web Application Works'),
    ('h2', 'Architecture'),
    ('p', 'A single-page application in plain HTML, CSS, and JavaScript (33 modules) talks to a Python server built only '
          'on the standard library (17 modules) with SQLite storage; there are no third-party dependencies. `engine.py` '
          'holds basic strategy, Hi‑Lo counting, 17 index plays, and the Monte Carlo simulator; `bj.js` is a JavaScript '
          'port checked against it on every hand. The server re-grades every lesson transcript with the Python engine '
          'before awarding XP, and checkpoint answers never leave the server. A Capacitor shell wraps the same code '
          'for iOS and Android.'),
    ('h2', 'Placement and the learning path'),
    ('p', 'Sign-up starts with a survey led by Ace, an original playing-card mascot: experience, goals, struggles '
          '(multi-select), schedule, and real skill checks such as hard 16 against a 10. A rule-based planner assigns '
          'one of five tracks (Smart Player, Strategy Master, Card Counter, Advantage Pro, and a 13-unit Expert Lab; '
          '191 lessons in all) and places the learner at a level-appropriate first unit, with a sentence explaining '
          'each decision. Checkpoints unlock by skill rating rather than waiting time: nine ratings (hard, soft, and '
          'pair strategy, counting, deck estimation, true count, indices, insurance, and betting) rise with practice, '
          'and each has its own adaptive trainer.'),
    ('h2', 'Lessons that teach before they test'),
    ('p', 'Each new idea opens with a three-part animated intro whose pictures are built from the sentence on screen, '
          'so the animation shows exactly what the text says (Figure 1, left). A worked example hand follows, then '
          '“Your turn.” After any decision, **Why** starts a walkthrough on the same table: Ace walks to each card, '
          'highlights it, and explains the decision in one or two short sentences, with win, tie, and lose chances '
          'from an exact expected-value engine (Figure 1, right). Strategy and deviation charts are available in '
          'regular lessons but hidden in checkpoints.'),
    ('figure', ['figures/concept-intro.jpg', 'figures/why-walkthrough.jpg'], 1.45,
     'Figure 1: Left: an animated concept intro, drawn from the sentence below it. Right: the “Why” walkthrough, with '
     'Ace explaining a decision on the table just played.',
     'Two screenshots. Left: a lesson card titled New idea, with animated cards on green felt above a short explanation. '
     'Right: a blackjack table with Ace the mascot beside it and a speech bubble explaining a play step by step.'),
    ('h2', 'Practice, play, and motivation'),
    ('p', 'Tools include strategy, count, deck-estimation, true-count, and index trainers, a free-play table that flags '
          'mistakes, a Shoe Challenge dealt and graded on the server, Hand Review, strategy charts, a House Edge '
          'Calculator, and a Bankroll Simulator with bet spreads and risk of ruin. Daily Hand, Rush, and Count Storm '
          'add short games; Casino Floor simulates a full table with chat-bubble players and a turn timer. Motivation '
          'comes from XP, streaks, quests with hidden gift rewards, a leaderboard, badges, and cosmetic card backs, '
          'felts, and coach outfits bought with earned chips. Questions cost Energy, and three correct in a row earn '
          'it back, so practice is paced without hard limits. Pro ($9.99 a month or $79.99 a year, in test mode) adds '
          'unlimited Energy, the advanced tracks, Casino Floor, and the casino map of real table rules.'),

    ('h1', 'Evaluation'),
    ('h2', 'Automated tests and browser checks'),
    ('p', 'All 110 tests pass. They cover authentication, the planner and placement (an unproven self-reported level '
          'does not skip ahead), lesson validity, server-side grading (invented or skipped questions are rejected), '
          'hidden checkpoint answers, the economy, quests, and the social features. A parity test compares the '
          'JavaScript and Python engines on every two-card hand, upcard, rule set, and true count from −6 to +8. The '
          'agent also walked through each change in a browser at phone and desktop widths.'),
    ('h2', 'User testing'),
    ('p', 'The proposal planned sessions with five to eight peers [run them, or state that they were not run]. Two '
          'informal tests were run instead. The author’s sister, who knew nothing about blackjack, went from the '
          'placement survey to her first lesson. She did not notice the short explanation after each answer, could '
          'not follow it when she did, wanted to choose several answers in the survey, and felt “thrown in the deep '
          'end” because she did not understand why answers were right. Her brother, who knew a little, agreed that '
          'new ideas needed visuals. These comments produced the animated intros, worked examples, the plain-language '
          'Why walkthrough, and multi-select survey questions. The revised lessons have not yet been re-tested.'),

    ('h1', 'Discussion and Future Work'),
    ('p', '[Connect the project to the course objectives here.] The project suggests that one person can direct an AI '
          'agent to build a substantial application quickly, but the author’s role did not shrink: deciding what to '
          'build, judging the result on a real phone, and bringing in real users were the parts the agent could not '
          'do. The agent was most reliable when the prompt described the user’s experience and a test or screenshot '
          'could confirm the fix. A rule-based planner and engine-generated questions kept the content verifiable, '
          'which matters for a subject involving money and risk.'),
    ('p', 'Next steps: (1) merge the paid version into the main site after grading and connect real billing; (2) '
          'redesign the interface for thumbs and ship native iOS and Android apps through Capacitor, within app-store '
          'rules for 18+ simulated gambling and card-counting content; (3) spaced review across days [@settles] and '
          'server-dealt practice questions; (4) placement thresholds tuned on learner data; and (5) a proper usability '
          'study of the revised lessons.'),

    ('h1', 'Conclusion'),
    ('p', 'Felt & Fortune began as a toolbox and became a coach, and most of that change happened in three days of '
          'conversation with an AI coding agent. Clear descriptions of what users felt, research before decisions, '
          'and verification on real devices turned those prompts into a working application.'),
]

ACKNOWLEDGMENTS = ('[Confirm wording against the course policy on AI tools:] The application, much of its research, '
                   'and drafts of this report were produced with Claude Code (Claude Opus 5.5) under the author’s '
                   'direction. The author set the goals and design, tested the work, and is responsible for it. Thanks '
                   'to the author’s sister and brother for testing.')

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
