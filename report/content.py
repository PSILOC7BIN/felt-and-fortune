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
    'authors': [('Henry Chambers', 'AME 434/534: Machine Learning for Media Arts (Fall 2026), Arizona State University')],
    'abstract': (
        'Felt & Fortune is a web app I built this semester that teaches blackjack, from your very first hand all the '
        'way to card counting and advantage play. I didn’t write the code by hand. I built the whole thing with Claude '
        'Code, an AI coding agent, between September 14 and November 30, 2026. I started on Claude Sonnet 5.5 and '
        'built a toolbox of drills, a simulator, and a results tracker. Then I switched to Claude Opus 5.5 when I '
        'decided to turn the site into a Duolingo-style coach. This report walks through how that went: the prompts '
        'I wrote, how the two models compared, the design decisions, and what I learned about working with an AI. I '
        'also explain how the finished app works (a placement survey, five tracks of 191 lessons, nine skill ratings, '
        'animated lessons, and a coach that explains your mistakes right on the table), how I tested it, and where '
        'I want to take it next.'
    ),
    'ccs': ['Applied computing → Interactive learning environments', 'Software and its engineering → Software development methods',
            'Human-centered computing → Web-based interaction'],
    'keywords': 'AI coding agents, generative AI, gamification, adaptive learning, blackjack',
    'acm_ref': ('Henry Chambers. 2026. Felt & Fortune: Building a Gamified Blackjack Coach with an AI Coding Agent. '
                'Final project report, AME 434/534: Machine Learning for Media Arts, Arizona State University.'),
}

BODY = [
    ('h1', 'Introduction'),
    ('p', 'Blackjack is one of the only casino games where skill actually changes the long-run result. If you play '
          'basic strategy, the house edge drops to about half a percent [@baldwin,@wizard], and if you count cards '
          'you can flip the edge to your side [@thorp]. The catch is that the skills stack: card values, then '
          'strategy, then the running count, the true count, bet sizing, and index plays [@wong,@schlesinger]. '
          'There are already good free tools for each piece [@aptoolbox,@bjtools], but none of them tells a '
          'beginner where to start, or tells someone who already knows the basics what they can skip.'),
    ('p', 'So I wanted to build one place that does that: a coach that figures out where you are and walks you the '
          'rest of the way. This report is just as much about *how* I built it, because the whole app was built by '
          'Claude Code [@claudecode], an AI coding agent, with me directing it in plain English. In this report I '
          'cover:'),
    ('list', [
        'How I built a big app by directing an AI agent: my actual prompts, the two models I used, and what worked.',
        'How the app works: placement, five tracks, skill-gated checkpoints, and animated lessons.',
        'How I tested it, including with real users, and my plans for native apps and a paid tier.',
    ]),

    ('h1', 'Background'),
    ('p', 'Gamification means using game design elements in things that aren’t games [@deterding], and studies '
          'mostly find it helps, depending on the context [@hamari]. Language apps use your practice history to decide '
          'what to review [@settles], and tutoring systems try to estimate what you already know [@corbett]. My '
          'planner is a rule-based expert system, an old and very explainable kind of AI [@buchanan]. AI coding '
          'agents are a newer idea: instead of just finishing a line of code, they read a whole project, run '
          'commands and tests, and edit many files to reach a goal you describe in plain language [@claudecode].'),

    ('h1', 'Building It with Claude Code'),
    ('h2', 'Timeline'),
    ('p', 'I started on **September 14** by studying AP Toolbox [@aptoolbox]. My first idea was to basically clone '
          'it, but its signed-in tools weren’t available to look at, and a copy wouldn’t really be my own work. That '
          'same day Claude Code and I built a first prototype: a strategy engine, drills, a simulator, a results '
          'tracker with shared bankrolls, and community pages. On **September 21** I pivoted to an original product, '
          'Felt & Fortune, gave it a 1970s editorial look, and presented it in my proposal. The next big round of '
          'work started on **November 23**, when I decided the site needed a real front door for beginners and '
          'rebuilt it as a Duolingo-style coach. The last week went into the coach, five tracks, the product '
          'features, and fixes from user testing (Section 6.2).'),
    ('h2', 'How I worked'),
    ('p', 'I only ever used Claude Code; the only thing I changed was the model. Every change went through the same '
          'loop. I told it what I wanted or what felt wrong, usually with a screenshot. It read the code, did '
          'research if it needed to, made a plan, and made the edits. Then it checked its own work by running the '
          'tests and clicking through the site in a built-in browser at phone and desktop sizes, and it committed to '
          'Git. Then I tried it on my own phone and laptop and told it what was still off. Three features made a big '
          'difference. **Deep research** sent out helper agents to search the web and write sourced reports; five of '
          'those (money-making models, competitors, cosmetics and quests, curriculum, and missing features) drove my '
          'biggest product decisions, and others collected real casino table rules. **Browser testing** caught '
          'layout bugs that tests can’t. **Memory** kept track of my standing decisions between sessions.'),
    ('h2', 'Sonnet 5.5 vs. Opus 5.5'),
    ('p', 'I used **Claude Sonnet 5.5** from the start, and it honestly did well at everything I gave it. The catch '
          'was that I had to be very, very specific, and it would do exactly what I said, no more and no less. When I '
          'switched to the Duolingo-style redesign, I switched to **Claude Opus 5.5**, and it was volumes better. '
          'It understood what I wanted much better, so I could talk to it more vaguely and it would still figure out '
          'what I meant. It took creative control and added things I never would have thought of on my own, and the '
          'artwork it designed (the mascot, card backs, felts, and animations) was amazing. In the last week alone, '
          'Opus wrote 3,656 responses and ran 78 research helpers. My takeaway: Sonnet is great when you know '
          'exactly what you want, and Opus is better when you want a creative partner.'),
    ('h2', 'The prompts that shaped the project'),
    ('p', 'My prompts were long and conversational, kind of like talking to a teammate. They mostly described what '
          'I wanted a user to feel and almost never mentioned files or code. Table 1 shows the ones that changed the '
          'product the most.'),
    ('table', 'Table 1: My prompts that changed the product (excerpts, in my own words)', [0.55, 3.0, 2.45], [
        ['Date', 'Prompt (excerpt)', 'What happened'],
        ['Nov 23', '“what is the difference between the EV Calculator and the Monte Carlo Simulator” … “lets merge them into one”',
         'Found two duplicate pages; merged them.'],
        ['Nov 23', '“have an AI build a personalized plan … a duolingo type structure … Apple colors and style”',
         'Survey, planner, lesson path, and a full redesign.'],
        ['Nov 23', '“go all in on this Duolingo/Apple style … the tools kinda do the same thing … rotatable 3D graphic”',
         'App-first rebuild; one job per tool; 3D discard tray.'],
        ['Nov 24', '“we should have like 4 preset tracks … equal large amount of content”', 'Goal-based tracks of equal size.'],
        ['Nov 24', '“build this out into a full real app for ios and andriod … do deep research”',
         'Money-making research; paid tier on its own branch; phone app shell.'],
        ['Nov 25', '“the placement test should actually work … do it off of skill rating”',
         'Real placement, Expert Lab, nine skill ratings that unlock checkpoints.'],
        ['Nov 25', 'My sister’s and brother’s feedback (Section 6.2)',
         'Animated intros, plain-language “Why”, multi-select survey.'],
        ['Nov 25', '“do research and look at real blackjack felts and apply your research”',
         'Fixed the table design in one pass.'],
        ['Nov 25', '“the coach should move around on the same table … one step at a time”',
         'Coach walkthrough on the table.'],
    ]),
    ('h2', 'What I learned about working with an AI'),
    ('list', [
        '**Ask it to research instead of describing it yourself.** The AI kept getting the blackjack felt wrong over and over while I tried to describe it in my own words. When I told it to research what real felts look like and design from that, it fixed it immediately.',
        '**Describe the experience, not the code.** Telling it my sister felt “thrown in the deep end” got better fixes than a feature list would have.',
        '**Research before big decisions.** I had my own ideas for pricing and locking features; the research showed app-store rules and evidence that changed my plan.',
        '**Show, don’t tell.** A screenshot of a bug got fixed in one try.',
        '**Say what must not change.** Phrases like “nothing more nothing less” kept it from adding things I didn’t want.',
    ]),

    ('h1', 'Design Process'),
    ('p', 'The design went through four stages. **Toolbox (September):** separate drills, a simulator, and a tracker '
          'with a 1970s look. **Coach (Nov 23):** I wanted a front door for beginners. I thought about having an AI '
          'write the plans or lessons, but that costs money for every user and could get blackjack math confidently '
          'wrong, so I went with a rule-based planner and questions generated by a tested strategy engine. '
          '**App-first (Nov 23–24):** the learning app became the whole site, mixing Apple’s design style '
          '[@applehig] with a playful learning-app feel, with colors darkened enough to pass contrast checks '
          '[@wcag]. I tried sideloading it onto my iPhone, but it felt like a website on a phone, so I put the '
          'native app on hold. **Product (Nov 24–25):** research on learning apps led to Energy instead of hard '
          'lesson limits, chips you earn, quests, cosmetics, and a Pro plan. Then user feedback reshaped the lessons, '
          'and research on real casino felts gave every table a printed layout.'),

    ('h1', 'How the App Works'),
    ('h2', 'Under the hood'),
    ('p', 'The front end is a single-page app in plain HTML, CSS, and JavaScript (33 modules). It talks to a Python '
          'server that only uses the standard library (17 modules), with SQLite for storage and no outside '
          'dependencies. `engine.py` holds basic strategy, Hi‑Lo counting, 17 index plays, and the Monte Carlo '
          'simulator. `bj.js` is a JavaScript copy of it, and a test checks that both agree on every hand. The '
          'server re-grades every lesson before giving out XP, and checkpoint answers never get sent to the browser, '
          'so you can’t cheat. A Capacitor shell wraps the same code for iPhone and Android.'),
    ('h2', 'Placement and the learning path'),
    ('p', 'Signing up starts with a survey led by Ace, the mascot (an original playing-card character). It asks about '
          'your experience, goals, what you struggle with (pick as many as you want), and your schedule, plus real '
          'skill checks like hard 16 against a dealer 10. A rule-based planner puts you on one of five tracks (Smart '
          'Player, Strategy Master, Card Counter, Advantage Pro, and a 13-unit Expert Lab, 191 lessons in total) and '
          'starts you at a level that fits, with a sentence explaining each choice. Checkpoints unlock by skill rating '
          'instead of waiting time. There are nine ratings (hard, soft, and pair strategy, counting, deck estimation, '
          'true count, indices, insurance, and betting), and each one has its own trainer.'),
    ('h2', 'Lessons that teach before they test'),
    ('p', 'Every new idea opens with a three-part animation, and each picture is built from the sentence on the '
          'screen, so it shows exactly what the text says (Figure 1, left). Then you watch a worked example hand, then '
          'it’s your turn. If you get something wrong, or tap **Why**, Ace walks around the same table, highlights each '
          'card, and explains the decision one short sentence at a time, with your chances of winning, tying, and '
          'losing (Figure 1, right). Strategy charts are open during regular lessons but hidden during checkpoints.'),
    ('figure', ['figures/concept-intro.jpg', 'figures/why-walkthrough.jpg'], 1.45,
     'Figure 1: Left: an animated intro, drawn from the sentence under it. Right: the “Why” walkthrough, with Ace '
     'explaining a decision on the table you just played.',
     'Two screenshots. Left: a lesson card titled New idea, with animated cards on green felt above a short explanation. '
     'Right: a blackjack table with Ace the mascot beside it and a speech bubble explaining a play step by step.'),
    ('h2', 'Practice, games, and motivation'),
    ('p', 'Outside of lessons there are trainers for every skill, a free-play table that tells you when you mess up, a '
          'Shoe Challenge dealt and graded on the server, Hand Review, strategy charts, a house edge calculator, and a '
          'bankroll simulator with bet spreads and risk of ruin. Daily Hand, Rush, and Count Storm are quick games, '
          'and Casino Floor simulates a full table with chat-bubble players and a turn timer. XP, streaks, quests with '
          'surprise gifts, a leaderboard, badges, and cosmetics you buy with earned chips keep people coming back. '
          'Each question costs Energy, but three right in a row earns it back. Pro ($9.99 a month or $79.99 a year, '
          'in test mode for now) adds unlimited Energy, the advanced tracks, Casino Floor, and a map of real casino '
          'table rules.'),

    ('h1', 'Testing'),
    ('h2', 'Automated tests'),
    ('p', 'All 110 automated tests pass. They cover sign-in, placement (claiming a skill you can’t prove doesn’t '
          'skip you ahead), lesson checks, server grading (made-up or skipped answers get rejected), hidden checkpoint '
          'answers, the in-app economy, quests, and the social features. One test checks that the JavaScript and Python '
          'engines agree on every two-card hand, dealer upcard, rule set, and true count from −6 to +8. Every change '
          'was also clicked through in a browser at phone and desktop sizes.'),
    ('h2', 'User testing'),
    ('p', 'I had my sister, who knew nothing about blackjack, go from the placement survey through her first lesson. '
          'She didn’t notice the short explanation after each answer, couldn’t follow it when she did, wanted to pick '
          'more than one answer on some survey questions, and said she felt “thrown in the deep end” because she '
          'didn’t understand why the right answers were right. My brother, who knew a little, agreed that new ideas '
          'needed visuals. Their feedback led directly to the animated intros, worked examples, the plain-language '
          'Why walkthrough, and multi-select survey questions. These two at-home tests are '
          'the user testing I’m reporting here, and I haven’t re-tested the new lessons yet.'),

    ('h1', 'Discussion'),
    ('h2', 'Challenges and decisions'),
    ('p', 'The hardest parts weren’t the code. **Scope:** cloning an existing tool wasn’t possible or worth it, so I '
          'built my own, and later I kept the paid version on a separate branch so the school version stayed stable. '
          '**The AI feature:** I picked rules over a language model for cost, correctness, and explainability. '
          '**Teaching beginners:** my sister’s test showed me that giving the right answer isn’t enough; people need '
          'to see why. **The felt:** the table design was wrong for several rounds until I asked for research instead '
          'of describing it.'),
    ('h2', 'Why it matters'),
    ('p', 'This is a machine learning for media arts class, and this project was really about using a machine '
          'learning model as a creative collaborator. Opus didn’t just write code; it designed the mascot, the card '
          'art, the table felts, and the animations, and it suggested features I wouldn’t have come up with. At the '
          'same time, my job didn’t shrink. Deciding what to build, judging it on a real phone, and getting real '
          'people to try it were things the AI couldn’t do. Keeping the blackjack math in rules and a tested engine, '
          'not a language model, kept every answer checkable, which matters for a topic that involves money and risk.'),
    ('h2', 'What’s next'),
    ('p', 'Next I want to (1) merge the paid version after grading and hook up real payments; (2) build a real '
          'thumb-first iPhone and Android app, following app-store rules for 18+ simulated gambling and card-counting '
          'apps; (3) add spaced review across days [@settles] and server-dealt practice hands; (4) tune placement '
          'using real learner data; and (5) run a proper user study on the new lessons.'),

    ('h1', 'Conclusion'),
    ('p', 'Felt & Fortune started as a toolbox and turned into a coach. The biggest thing I learned this semester is '
          'that working with an AI is its own skill: describe what users feel, ask it to research instead of '
          'guessing, show screenshots, and always check the result on a real device. Doing that, and picking the '
          'right model for the job, turned my prompts into a real app.'),
]

ACKNOWLEDGMENTS = ('I built the app, much of its research, and drafts of this report with Claude Code (Claude Sonnet '
                   '5.5, then Claude Opus 5.5). I set the goals and the design, tested everything, and I’m responsible '
                   'for the final work. Thanks to my sister and brother for testing it.')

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
    'applehig': 'Apple Inc. 2026. Human Interface Guidelines: Color. Retrieved November 30, 2026 from https://developer.apple.com/design/human-interface-guidelines/color',
    'wcag': 'World Wide Web Consortium. 2023. Web Content Accessibility Guidelines (WCAG) 2.2. W3C Recommendation. Retrieved November 30, 2026 from https://www.w3.org/TR/WCAG22/',
}
