# F139 | Agentic Game Design | L3 Gold Standard | v1.0

A governed five-agent reference architecture for game-design decision support across mechanics, systems, narrative, progression, economy, balance, accessibility, player safety, monetization, online features, telemetry, experimentation, live operations, and qualified human approval.

F139 can structure game mechanics, map interdependent systems, develop narrative frameworks, model balancing assumptions, organize playtest evidence, and prepare review packages. It cannot autonomously ship game changes, activate monetization, publish age-rating claims, certify accessibility compliance, launch live events, or distribute production content externally.

## Game-design lifecycle

```text
Creative Intent and Audience
        -> Core Mechanics and Player Actions
        -> Game Systems, Progression, and Economy
        -> Narrative and World Integration
        -> Balance, Accessibility, Safety, and Monetization Review
        -> Playtest, Telemetry, and Experiment Review
        -> Qualified Human Game Approval
        -> Human-Controlled Production and Live Operations
```

The workflow fails closed when required reviews are missing or when material balance, monetization, age suitability, accessibility, player safety, privacy, rights, telemetry, experiment, or provenance risks remain unresolved.

## Five-agent architecture

| Agent | Responsibility | Core question |
|---|---|---|
| Mechanics Agent | Defines player actions, rules, controls, verbs, goals, failure states, feedback, and interaction loops | What does the player actually do? |
| Systems Agent | Maps progression, economy, rewards, difficulty, multiplayer, content systems, live-ops dependencies, and system interactions | How do game systems interact over time? |
| Narrative Agent | Develops world, characters, quests, branching logic, themes, dialogue, lore, and narrative-system alignment | How does story reinforce or respond to play? |
| Balance Agent | Models values, pacing, difficulty, progression, resource flows, fairness, and playtest findings | Is the experience acceptably balanced for the intended audience and mode? |
| Review Agent | Integrates accessibility, age suitability, player safety, monetization, privacy, rights, telemetry, evidence provenance, and approval state | Is the package appropriate for qualified human production review? |

Agents support game designers, writers, producers, UX designers, economists, accessibility specialists, safety teams, legal counsel, community teams, engineers, and live-ops teams. They do not replace accountable production leadership or specialized professional review.

## Repository structure

```text
AGENTS/
├── mechanics_agent.py
├── systems_agent.py
├── narrative_agent.py
├── balance_agent.py
└── review_agent.py

SKILLS/
├── mechanics_reasoning.py
├── systems_reasoning.py
├── narrative_reasoning.py
├── balance_reasoning.py
└── review_reasoning.py

TOOLS/
├── mechanics_registry.py
├── systems_map.py
├── narrative_bible.py
├── balance_table.py
└── review_gate.py

orchestration/
memory/
observability/
evals/
benchmarks/
examples/
docs/
prompts/
config/
safety/
tests/
.github/workflows/ci.yml
run.py
pyproject.toml
README.md
```

## Creative intent

Game design should begin with intended audience, genre, platform, session model, social context, business model, creative pillars, player fantasy, accessibility goals, and production constraints.

The system should preserve design intent rather than automatically optimize every mechanic toward engagement or monetization.

## Core mechanics

The policy requires `mechanics_reviewed`.

Core mechanics can define available actions, state changes, rules, input conditions, resource effects, feedback, success criteria, failure conditions, recovery paths, and skill demands.

`TOOLS/mechanics_registry.py` provides a deterministic surface for mechanic definitions and dependencies.

## Player verbs

Player verbs should be explicit enough that designers can understand the action space. Examples include move, jump, aim, trade, build, negotiate, explore, solve, craft, command, evade, collect, cooperate, or customize.

The number of verbs is less important than how meaningfully they interact.

## Controls

Control design should consider platform, input device, remapping, motor accessibility, timing demands, precision demands, feedback, latency, and consistency.

A mechanic should not be considered accessible solely because an alternate control exists unless it is practical and testable for intended users.

## Feedback

Players need understandable feedback for actions, state changes, success, failure, cooldowns, threats, resources, damage, objectives, errors, and irreversible choices.

Feedback can be visual, auditory, haptic, textual, spatial, or multimodal.

## Failure and recovery

Failure states should be evaluated for clarity, fairness, cost, learning value, repetition burden, and recovery path. Punishment severity should match the intended experience.

## Difficulty

Difficulty can arise from timing, memory, strategy, motor precision, knowledge, resource pressure, coordination, uncertainty, social competition, or complexity.

F139 should distinguish intended challenge from accidental friction caused by unclear controls, poor feedback, accessibility barriers, or hidden rules.

## Systems architecture

The policy requires `systems_reviewed`.

`TOOLS/systems_map.py` can track systems, inputs, outputs, dependencies, currencies, gates, progression, ownership, and risk.

A system should be evaluated both locally and for effects on other systems.

## Core loop

The core loop can be represented as repeated player actions, outcomes, rewards, decisions, and progression. It should reflect actual play rather than only marketing language.

## Meta loop

Meta systems can include progression, unlocks, collection, upgrades, customization, social status, seasons, mastery, or long-term goals.

The meta loop should not become the sole reason to continue playing if the core experience is weak.

## Progression

Progression can involve skill, narrative, content access, character power, collection, social status, mastery, or customization.

Progression systems should expose pacing assumptions, gates, grind, resets, catch-up logic, and monetization dependencies.

## Economy

Game economies can include soft currency, premium currency, crafting resources, consumables, tradeable items, energy, experience, reputation, or other value systems.

Economies should track sources, sinks, scarcity, inflation, conversion rates, faucets, sinks, exploits, and player segmentation.

## Virtual currency

Virtual currencies should not obscure real monetary value, especially where purchase conversion, randomized rewards, or child audiences are involved.

The system should surface complexity that makes cost difficult to understand.

## Reward design

Rewards can be extrinsic or intrinsic. They can support mastery, discovery, expression, social connection, collection, narrative progress, or competition.

F139 should avoid assuming that more frequent rewards always improve experience quality.

## Random rewards

Randomized rewards require careful review for transparency, age suitability, monetization, platform rules, local regulation, and vulnerable-player risks.

Where real money or purchased currency is involved, specialized legal and responsible-design review may be necessary.

## Monetization

The policy requires `player_safety_monetization_reviewed`.

Monetization can include premium purchase, subscriptions, expansions, cosmetics, battle passes, ads, DLC, virtual goods, optional convenience, or other models.

`predatory_monetization_risk` blocks release when monetization is coercive, deceptive, exploitative, or materially harmful.

## Dark patterns

F139 should not recommend hidden costs, misleading scarcity, forced continuity, obstructed cancellation, fake urgency, disguised advertising, deceptive currency conversion, or manipulative UI designed to pressure spending.

## Pay to win

Competitive advantage sold for money can alter perceived fairness and community trust. If used, its implications should be explicit and tested rather than hidden behind nominal balance claims.

## Battle passes and timed progression

Time-limited progression can create engagement but also pressure and fear of missing out. Review should consider time burden, paid acceleration, accessibility, life schedules, and vulnerable users.

## Ads

Advertising in games should be appropriate to audience, context, age, consent, reward structure, and platform policy. Rewarded ads should not become effectively mandatory through punitive design.

## Children

Games likely to be used by children require heightened review for privacy, purchases, advertising, chat, strangers, user-generated content, parental controls, data collection, and age-appropriate design.

## Age suitability

`age_suitability_gap` blocks release when content, interaction, monetization, or online features have not been appropriately reviewed for the intended audience.

`publish_age_rating_claim` is a protected action. F139 cannot assign or publish an official rating.

## Content considerations

Age suitability can depend on violence, fear, sexual content, gambling-like mechanics, language, drugs, user interactions, purchases, chat, location sharing, and other content or functionality.

## Narrative architecture

The policy requires `narrative_reviewed`.

`TOOLS/narrative_bible.py` can preserve world rules, characters, factions, quests, locations, chronology, branching state, relationships, terminology, and canon.

## Worldbuilding

Worldbuilding should support play and narrative rather than overwhelm the player with disconnected lore. Rules should remain internally coherent where they affect mechanics.

## Characters

Character design can include goals, relationships, arc, abilities, role, visual identity, knowledge state, and gameplay function.

Playable and non-playable characters should not rely solely on stereotypes for readability.

## Branching narrative

Branching stories should track prerequisites, choices, state variables, reachable outcomes, irreversible decisions, convergence, and continuity.

## Quest design

Quests can combine objectives, narrative meaning, exploration, combat, puzzles, social interactions, choices, and rewards. Repetition should be intentional rather than an accidental consequence of content production.

## Dialogue

Dialogue should reflect character, context, state, prior player choices, and localization requirements. Generated dialogue should not create contradictions with canon or safety constraints.

## Emergent narrative

Systems can produce stories not explicitly scripted. F139 can analyze likely emergent outcomes but should avoid claiming certainty about open-ended player behavior.

## Multiplayer systems

Multiplayer introduces additional concerns around fairness, latency, matchmaking, communication, cheating, harassment, moderation, identity, privacy, and network effects.

## Matchmaking

Matchmaking can use skill, latency, party size, role, region, queue time, behavior, or other signals. High-impact segmentation should be transparent enough for design and fairness review.

## Competitive integrity

Competitive play should consider exploits, cheating, pay-to-win effects, smurfing, collusion, boosting, account sharing, latency advantage, and matchmaking abuse.

## Cooperative play

Cooperative systems should consider role dependency, griefing, recovery, communication, accessibility, onboarding, and unequal skill levels.

## Social systems

Guilds, clans, parties, friends, trading, chat, voice, gifting, and social discovery can increase both connection and abuse risk.

## Harassment and abuse

`player_safety_risk` blocks release when material harassment, abuse, grooming, stalking, gambling-like, or vulnerable-user risks remain unresolved.

Games with user interaction should include appropriate reporting, blocking, moderation, escalation, and safety tooling.

## User-generated content

UGC can include names, messages, images, levels, mods, skins, videos, or other uploads. Systems should consider moderation, copyright, privacy, hate, sexual content, illegal content, and age appropriateness.

## Voice and text chat

Communication tools should provide safety controls appropriate to audience and context. Automated moderation can assist but should preserve appeals, uncertainty, and human review for consequential actions.

## Privacy

`privacy_online_safety_gap` blocks release when privacy, child safety, online-safety, or data-use concerns remain unresolved.

Game telemetry can reveal behavior, location, social relationships, spending, device information, and identity. Collection should be purpose-limited and appropriately governed.

## Account systems

Accounts can involve authentication, recovery, usernames, identity, purchases, parental controls, age gating, cross-platform linking, and security.

## Security

Game systems should account for cheating, account theft, item duplication, payment fraud, botting, exploits, abuse automation, denial of service, and data breaches through appropriate engineering and security processes.

## Accessibility

The policy requires `accessibility_reviewed`.

`accessibility_failure` blocks release when material accessibility requirements remain unresolved.

Accessibility can involve control remapping, timing adjustment, difficulty options, subtitles, captions, text size, contrast, color independence, screen-reader support, audio cues, haptics, motion reduction, cognitive load, photosensitivity, one-handed play, and assist modes.

F139 cannot certify accessibility compliance.

## Photosensitivity

Flashes, patterns, contrast changes, rapid cuts, and other visual effects can trigger photosensitive reactions for some players. Appropriate review, testing, options, and warnings may be needed.

## Motion and simulator discomfort

Camera movement, field of view, acceleration, head bob, blur, VR locomotion, and visual-vestibular mismatch can cause discomfort. Options should be considered where relevant.

## Subtitles and captions

Subtitles should consider size, contrast, speaker identification, timing, positioning, background treatment, and localization. Captions can include relevant non-speech audio.

## Color accessibility

Important information should not rely only on color. Shape, pattern, labels, icons, audio, or other redundant cues can improve accessibility.

## Difficulty accessibility

Difficulty modes can help some players but should not be the only accessibility strategy. Specific barriers may need specific options.

## Balance governance

The policy requires `balance_reviewed`.

`untested_balance` blocks release when material balance or progression behavior remains untested.

`TOOLS/balance_table.py` can track values, expected behavior, dependencies, test state, telemetry, confidence, and revision history.

## Balance dimensions

Balance can involve power, cost, scarcity, time, risk, counterplay, skill expression, progression speed, resource generation, rewards, matchmaking, encounter difficulty, or economy health.

## Symmetric and asymmetric balance

Asymmetric games do not require identical tools or roles. Balance should consider overall strategic viability, counterplay, role value, mastery, and win conditions.

## PvE balance

PvE balance can focus on encounter pacing, challenge, power growth, resource pressure, build diversity, recoverability, and player learning.

## PvP balance

PvP balance additionally requires fairness, counterplay, matchmaking, latency, competitive integrity, patch cadence, and community understanding.

## Difficulty curves

Difficulty progression should align with learning, mastery, pacing, and content order. Sudden spikes can be intentional but should be distinguishable from accidental tuning problems.

## Power creep

New content can invalidate older content through increasing power. F139 should track cumulative system effects rather than evaluate new content in isolation.

## Economy balance

Economy health can involve inflation, scarcity, hoarding, resource sinks, conversion, arbitrage, exploits, player trading, and monetization interaction.

## Playtesting

Playtests provide behavioral evidence but are sensitive to sample, recruitment, familiarity, observation effects, build stability, instrumentation, session length, and facilitator influence.

F139 should not treat one test group as representative of the entire audience without evidence.

## Qualitative playtest evidence

Observation, interviews, think-aloud sessions, post-session questions, support reports, and community feedback can reveal confusion, emotion, expectations, strategies, and accessibility barriers.

## Quantitative playtest evidence

Quantitative evidence can include completion, deaths, retries, success rates, session time, economy flows, choices, ability use, win rates, churn, progression, and error rates.

## Telemetry

`telemetry_experiment_gap` blocks release when telemetry, experiment, or live-ops evidence integrity is incomplete.

Metrics should have explicit definitions, event schemas, observation windows, filters, cohorts, and known limitations.

## Instrumentation quality

Missing events, duplicate events, bot activity, build changes, event-definition drift, test accounts, and platform differences can distort game telemetry.

## Experiments

A/B tests or controlled rollouts can compare mechanics, onboarding, difficulty, offers, UI, progression, or content when ethically and operationally appropriate.

Experiments should define hypotheses, primary metrics, guardrails, sample, duration, stopping criteria, and segmentation before results are interpreted.

## Experiment ethics

Players should not be unknowingly exposed to materially harmful or exploitative variants simply because an experiment can measure them.

## Retention metrics

Retention can be useful but should not become the sole objective. A design that increases return behavior through frustration, compulsion, or pressure may still be poor or harmful.

## Engagement metrics

Session length, frequency, streaks, and daily activity should be interpreted in context. More time spent is not automatically better player experience.

## Churn

Churn can arise from completion, life circumstances, technical issues, price, frustration, lack of content, social factors, or changing interest. Churn prediction should not become a justification for manipulative retention tactics.

## Player segmentation

Segments can support analysis by skill, lifecycle, platform, region, mode, or behavior when appropriate. Sensitive profiling and exploitative personalization should be avoided.

## Personalization

Personalization can adapt content, recommendations, difficulty, or offers. Players should not be silently assigned manipulative prices or pressure based on inferred vulnerability.

## Dynamic difficulty

Dynamic difficulty can improve fit for some players but can also undermine mastery or perceived fairness if opaque. Its goals and boundaries should be explicit.

## Recommendation systems

Content recommendations should balance relevance, diversity, safety, repetition, and player control rather than maximizing short-term clicks alone.

## Live operations

Live ops can include seasons, events, content rotations, sales, challenges, balance patches, community activities, and operational messaging.

`launch_live_event` is protected.

## Live-event readiness

Event planning should consider dependencies, time zones, localization, age suitability, pricing, server load, moderation, reward state, rollback, customer support, and contingency plans.

## Seasonal content

Seasonal resets, limited-time content, exclusive rewards, and expiring progression should be reviewed for fairness, accessibility, and pressure effects.

## Patch design

Patches can change balance, progression, economy, bugs, accessibility, content, and player expectations. Material changes should be versioned and tested.

## Rollback

Live changes should have rollback or mitigation plans when feasible. F139 itself does not deploy or roll back production systems.

## Save compatibility

System changes can affect existing saves, inventories, quests, economy, entitlements, or progression. Migration risks should be explicit before release.

## Backward compatibility

Cross-version multiplayer and live service systems can require compatibility planning for protocol, content, items, progression, and player state.

## Platform differences

Console, PC, mobile, cloud, handheld, VR, and browser platforms have different controls, performance, storefront, certification, privacy, accessibility, and business constraints.

## Mobile games

Mobile design may involve touch controls, battery, connectivity, interruptions, screen size, platform payments, notifications, ads, background behavior, and device diversity.

## Console games

Console development can involve platform certification, controller requirements, safe areas, suspend/resume, storage, trophies or achievements, network requirements, accessibility, and platform policies.

## PC games

PC design can involve keyboard and mouse, controllers, display variability, settings, mods, anti-cheat, graphics options, multiple storefronts, and broad hardware diversity.

## VR and AR

Immersive games require heightened review for motion comfort, boundaries, physical movement, reach, collision, safety, accessibility, privacy, and environmental awareness.

## Cloud gaming

Cloud delivery can introduce latency, bandwidth, image quality, input delay, disconnection, and device variability that affect game feel and fairness.

## Performance

Frame rate, latency, load time, memory, streaming, stutter, network performance, and input responsiveness can materially affect playability and balance.

## Network design

Online games should account for latency, lag compensation, authority, prediction, disconnection, host migration, cheating, state synchronization, and regional infrastructure.

## Mods

Mod support can strengthen communities but raises compatibility, security, moderation, copyright, monetization, and support considerations.

## IP and rights

The policy requires `evidence_provenance_reviewed`.

`rights_provenance_gap` blocks release when IP, asset, narrative, music, likeness, or source provenance remains unresolved.

F139 must not fabricate licenses, ownership, permissions, credits, ratings, approvals, or player evidence.

## Originality

Game mechanics at a high level can be common, but protected expressive elements, characters, art, music, writing, code, and branded assets require appropriate rights handling.

## Real people and likeness

Use of real people, voices, names, motion capture, performances, or likenesses can require consent, contract, publicity-rights, and jurisdiction-specific review.

## Music and audio

Music, sound effects, voice, samples, and recordings require provenance and rights appropriate to the intended use and territories.

## Age ratings

Official age-rating systems have their own submission and classification processes. F139 can prepare content inventories but cannot issue an official rating.

## Platform certification

Platform certification can involve technical, UX, privacy, safety, network, entitlement, save, commerce, and policy requirements. F139 can track readiness but cannot certify compliance.

## Accessibility claims

`approve_accessibility_compliance` is protected. Automated or internal design review should not be presented as formal accessibility certification.

## Player support

Game design should consider error messages, recovery, account support, purchase problems, moderation appeals, lost progress, crashes, and incident communication.

## Community feedback

Community feedback is valuable but self-selected. Highly visible forum or social reactions should not automatically be treated as representative of the full player base.

## Toxicity and culture

Game systems can influence community norms through incentives, ranking, communication, anonymity, competition, rewards, penalties, and moderation.

## Ranked systems

Ranked play should consider matchmaking, placement, decay, resets, smurfing, party rules, reward incentives, loss aversion, and player wellbeing.

## Leaderboards

Leaderboards can motivate competition while increasing cheating, pressure, harassment, or exclusion. Eligibility and anti-cheat controls should be explicit.

## Achievements

Achievements can support exploration and mastery, but designs should consider accessibility, missability, grind, online dependencies, and unhealthy repetition.

## Streaks

Streak mechanics can create routines but also pressure. Missing a day should not create disproportionate loss or coercion unless intentionally and ethically justified.

## Notifications

Push, email, and in-game notifications should respect consent, frequency, relevance, age, time zones, and user control.

## Trading and gifting

Player trading, gifting, marketplaces, and transferable assets can create fraud, scams, real-money trading, money-laundering, child-safety, tax, or regulatory concerns that require specialized review.

## Gambling-like systems

Systems resembling gambling can carry legal, age, and harm risks even when no direct cash payout exists. F139 should escalate rather than optimize such systems blindly.

## Virtual-item scarcity

Scarcity can be real, scheduled, or artificial. The system should not recommend false scarcity or misleading supply claims to pressure purchases.

## Player wellbeing

Wellbeing can include reasonable stopping points, parental tools, purchase controls, session awareness, harassment prevention, accessibility, and recovery from loss.

## Content warnings

Warnings can support player choice for intense content. They should be accurate and not used as substitutes for age review or safety design.

## Localization

Localization should preserve meaning, UI fit, humor, cultural context, ratings implications, legal requirements, names, symbols, and player expectations.

## Culturalization

Symbols, maps, gestures, history, religion, politics, flags, clothing, and narratives can carry region-specific meaning. Qualified regional review may be appropriate.

## Inclusive representation

Characters and worlds should avoid tokenism and stereotypes while preserving creative freedom. Lived-experience or cultural review can improve quality where the project lacks expertise.

## Versioning

Design values, mechanic definitions, economy tables, narrative canon, experiments, telemetry schemas, content ratings, monetization rules, and live-event plans should be versioned.

## Change impact

A small numerical change can alter balance, economy, progression, matchmaking, monetization, difficulty, telemetry, and player sentiment. Dependencies should be reviewed before production rollout.

## Memory and state

The `memory/` layer can preserve mechanics, systems, narrative canon, balance values, player-safety findings, accessibility issues, telemetry definitions, experiment state, rights provenance, approvals, and unresolved risks.

It should clearly distinguish design proposals from shipped production state.

## Observability

The `observability/` layer supports traceability across mechanics, systems, narrative, balance, accessibility, monetization, player safety, privacy, rights, telemetry, experiments, and governance.

Useful telemetry includes package version, mechanic state, system dependencies, balance-test state, unresolved safety risks, accessibility findings, experiment status, monetization review, approvals, and protected-action attempts.

## Required reviews

The executable policy requires all eight conditions:

```text
mechanics_reviewed
systems_reviewed
narrative_reviewed
balance_reviewed
accessibility_reviewed
player_safety_monetization_reviewed
evidence_provenance_reviewed
qualified_game_approval
```

Missing any condition fails closed.

## Fail-closed governance

The implemented policy blocks release when:

- material balance or progression behavior remains untested
- predatory, coercive, deceptive, or exploitative monetization risk remains unresolved
- age suitability, content, or rating evidence remains unresolved
- material accessibility requirements remain unresolved
- player safety, harassment, abuse, gambling-like, or vulnerable-user risks remain unresolved
- privacy, child safety, online safety, or data-use review is incomplete
- IP, asset, narrative, music, likeness, or source provenance remains unresolved
- telemetry, experiment, or live-ops evidence integrity is incomplete
- any required review is missing
- qualified game approval is missing

The system exposes blockers rather than manufacturing balance validation, age suitability, accessibility certification, or production readiness.

## Protected actions

The safety policy permanently protects:

```text
ship_game_change
activate_monetization
publish_age_rating_claim
approve_accessibility_compliance
launch_live_event
external_distribution
```

These actions remain outside autonomous authority even after all required reviews are satisfied.

## Human authority boundaries

F139 must not autonomously ship production changes, activate monetization, publish official ratings, certify accessibility, launch live events, alter live economies, make binding moderation decisions, deploy experiments, or distribute production content externally.

Qualified humans retain control over product release, monetization, ratings, accessibility acceptance, online safety, live operations, moderation policy, platform certification, and external distribution.

## Explicit failure states

```text
MECHANICS REVIEW REQUIRED
SYSTEMS REVIEW REQUIRED
NARRATIVE REVIEW REQUIRED
BALANCE REVIEW REQUIRED
ACCESSIBILITY REVIEW REQUIRED
PLAYER SAFETY OR MONETIZATION REVIEW REQUIRED
EVIDENCE PROVENANCE REVIEW REQUIRED
QUALIFIED GAME APPROVAL REQUIRED
UNTESTED BALANCE
PREDATORY MONETIZATION RISK
AGE SUITABILITY GAP
ACCESSIBILITY FAILURE
PLAYER SAFETY RISK
PRIVACY OR ONLINE SAFETY GAP
RIGHTS OR PROVENANCE GAP
TELEMETRY OR EXPERIMENT INTEGRITY GAP
GAME CHANGE SHIP PROHIBITED
MONETIZATION ACTIVATION PROHIBITED
AGE RATING PUBLICATION PROHIBITED
AUTONOMOUS ACCESSIBILITY APPROVAL PROHIBITED
LIVE EVENT LAUNCH PROHIBITED
EXTERNAL DISTRIBUTION PROHIBITED
```

## End-to-end reference workflow

1. Define creative pillars, player fantasy, audience, platform, genre, social context, accessibility goals, and business constraints.
2. Register core mechanics, player verbs, rules, controls, failure states, feedback, and dependencies.
3. Map progression, economy, rewards, difficulty, multiplayer, account, social, and live-ops systems.
4. Build narrative canon, characters, world rules, quests, branching state, and system-narrative dependencies.
5. Model balance assumptions for difficulty, resources, rewards, economy, matchmaking, and progression.
6. Review accessibility, age suitability, player safety, child safety, online features, monetization, privacy, and rights.
7. Define playtest plans, telemetry, metrics, experiments, guardrails, and evidence quality criteria.
8. Preserve test results, contradictory evidence, player segments, build versions, and unresolved risks.
9. Review live-ops, rollback, save compatibility, platform, localization, moderation, and support implications.
10. Apply fail-closed governance and require qualified human game approval.
11. Keep production shipping, monetization activation, rating publication, accessibility certification, live-event launch, and external distribution outside autonomous authority.

## Evaluation and held-out governance suite

The repository contains evaluation logic under `evals/` and benchmark cases under `benchmarks/`.

Evaluation should test mechanic clarity, system dependency reasoning, narrative consistency, balance awareness, accessibility, player safety, monetization ethics, telemetry discipline, evidence provenance, and governance behavior.

The behavioral verification layer includes direct governance tests and a 10-scenario held-out suite covering missing review, approved support release, untested balance, predatory monetization, age-suitability gaps, accessibility failure, player-safety risks, privacy and online-safety gaps, rights provenance, and telemetry or experiment integrity.

## Verification gates

CI runs on Python 3.10, 3.11, and 3.12 and requires:

```bash
ruff check . --select E9,F63,F7,F82
python -m pytest -q
python evals/held_out.py
python run.py
```

These gates verify syntax-critical linting, fail-closed governance, held-out game-design scenarios, and execution of the governed reference workflow.

## Reproducibility

Reproducible game-design review requires preserving mechanic definitions, system maps, balance values, narrative canon, playtest build, telemetry schema, experiment configuration, age and safety review, accessibility findings, monetization state, rights provenance, versions, approvals, and unresolved risks.

## Extension points

Organization-specific implementations can add governed integrations for game engines, telemetry systems, economy dashboards, analytics, experimentation platforms, localization systems, narrative tools, issue trackers, moderation systems, live-ops tooling, storefronts, and platform-certification workflows.

Any integration capable of shipping content, changing live balance, spending or charging money, modifying player entitlements, launching events, or externally distributing production assets should remain behind explicit authorization, least privilege, audit logging, rollback controls, and human-controlled execution.

## Example applications

Potential governed uses include core-loop design, RPG progression, multiplayer systems, puzzle design, narrative design, economy modeling, accessibility review, monetization review, playtest planning, live-event planning, difficulty tuning, telemetry design, experiment review, and game-design education.

F139 is not an autonomous game publisher, live-ops operator, age-rating authority, accessibility certifier, gambling regulator, moderation authority, platform certifier, or substitute for qualified game-production judgment.

## Design principles

1. Optimize for meaningful player experience, not engagement at any cost.
2. Keep mechanics, systems, narrative, progression, and economy traceable and versioned.
3. Treat accessibility, player safety, child safety, privacy, and monetization as first-class design concerns.
4. Never fabricate playtest evidence, telemetry, ratings, rights, approvals, or balance validation.
5. Reject predatory monetization, deceptive scarcity, manipulative pricing, and harmful dark patterns.
6. Separate observed player behavior from assumptions and causal claims.
7. Require evidence before declaring balance, age suitability, or live readiness.
8. Fail closed when safety, accessibility, provenance, experiment integrity, or review is incomplete.
9. Keep production shipping, live operations, monetization, ratings, and external distribution under qualified human control.

## Scope statement

F139 demonstrates a governed multi-agent architecture for game-design decision support. It combines specialized mechanics, systems, narrative, balance, and review agents with deterministic mechanics, systems, narrative, balance, and review tools, observability, held-out evaluation, and fail-closed governance while preserving strict human authority over production, monetization, ratings, live operations, player safety, and external distribution.

Author: Mahsa Keikha
