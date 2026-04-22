# Write-Up: Design Rationale for The Daily Reflection Tree

## Why these specific questions

The hardest constraint in this assignment isn't the code — it's writing questions that a tired person at 7pm will actually pause over rather than click through. I designed around one test: *would this question create a moment of honest recognition, or would it just tell me what I already want to believe?*

**The opening question ("one word for today")** is intentionally unanchored. It bypasses the analytical brain that wants to manage impressions and captures something more reflexive. "Frustrated" and "Drained" are different words — the first implies external cause, the second implies internal depletion — but both route to the same harder Axis 1 branch. The word itself isn't the data; what the employee *does* with that word in the follow-up is.

**Axis 1** uses a two-question structure rather than one direct locus question. Asking "did you have an internal or external locus of control today?" would be answered dishonestly by almost everyone. Instead, the tree asks attribution questions in disguise. "What made it happen?" after a good day surfaces whether the person naturally owns their success or attributes it elsewhere. The follow-up question then deepens: for those already leaning internal, it tests whether that agency held when things went wrong; for those leaning external, it asks whether they can retrospectively identify a moment of choice. This structure means even someone who answers "externally" in Q1 can arrive at an internal reflection if they recognize agency in Q2 — which is more honest to the research than a single binary question.

**Axis 2's** opening question uses four options that deliberately mix behaviors with emotional states. "I held back because it didn't feel worth the effort" and "I felt frustrated others weren't matching my effort" are both entitlement-signal options, but from different phenomenological angles — one is about disengagement, the other is about comparison. The follow-up questions are where the real differentiation happens: for the contribution path, I ask *what drove it*, because even contribution behavior can be entitlement-adjacent ("I was hoping it would be recognized"). For the entitlement path, I ask *what you did with that feeling* — a question that creates space for the person to show they can self-regulate even when the entitlement impulse was real.

**Axis 3's** opening question is sequenced from narrow to wide (self → team → colleague → customer), which makes the choice feel like a genuine spectrum rather than an obvious good/bad binary. The self-path follow-up question — "was there anyone having a harder time than you?" — is designed to be gently activating. It doesn't shame; it just invites the employee to cast their eyes outward, often for the first time that day.

## How I designed the branching

The key structural decision was using **accumulated signals** rather than single-answer routing for the axis-final decision. Each axis has two questions; each answer carries a signal. The reflection you receive is based on which pole won across both questions, not just the last one. This means someone who gives an external answer first but then recognizes their agency in Q2 can still arrive at the internal reflection — because that recognition is the thing worth affirming.

The main trade-off I made was **depth vs breadth**. A richer tree might have 4-5 questions per axis and 16+ distinct reflections per axis. I chose two questions per axis because the law of diminishing returns in self-reflection is steep: the third introspective question in a row usually produces worse answers than the second. Five minutes is a real constraint. The goal is one genuine pause per axis — one moment of "huh, I hadn't thought about it that way" — not exhaustive psychological profiling.

The **bridge nodes** were a deliberate design choice to let the axes feel connected rather than modular. The transition from Axis 1 to 2 ("not how you handled things — but what you gave") reframes the implicit question: from "did I control my situation?" to "did I give beyond myself?" This mirrors how the psychological research actually connects — agency (Axis 1) is a precondition for genuine contribution (Axis 2), and contribution to others is what widens the radius of concern (Axis 3). The axes aren't independent quizzes; they're a progression.

The **eight summary reflections** were written with one principle: no combination should feel like a failure verdict. The `external+entitlement+selfcentric` summary doesn't say "you had a bad day, try harder." It names the heaviness honestly and ends on a single forward-looking question. The `internal+contribution+altrocentric` summary doesn't say "you're perfect." It names what was good and gestures toward the one remaining layer. The tree's job is to give the employee an accurate picture, not a flattering or deflating one.

## Psychological sources

**Locus of Control (Rotter, 1954):** The foundational insight is that locus is a stable trait but can be influenced by experience. People who attribute good outcomes to internal factors and bad outcomes to external ones are operating with a self-serving attribution bias. My questions try to surface both — asking about wins *and* difficulties within the same axis, so the tree can detect this asymmetry.

**Growth Mindset (Dweck, 2006):** A growth mindset person sees failure as information. A fixed mindset person sees it as verdict. My Axis 1 Q2 options probe this: "I changed my approach on the spot" and "I asked for help" are both growth responses; "I pushed through even when it wasn't working" is rigidity (a form of fixed mindset), and "I let it derail me" is resignation. I deliberately included rigidity as an option because some employees who would self-describe as high-agency are actually high-effort but low-adaptability — which is meaningfully different.

**Psychological Entitlement (Campbell et al., 2004):** The key insight is that entitlement is largely invisible to the person holding it. It doesn't feel like entitlement; it feels like justified expectation. My Axis 2 questions approach this obliquely — asking about *what motivated effort* and *what you did with imbalance feelings* rather than "do you feel entitled?" The reflections name the pattern without weaponizing it.

**Organizational Citizenship Behavior (Organ, 1988):** OCB is defined as discretionary behavior that goes beyond formal requirements. My Axis 2 follow-up for the contribution path explicitly maps Organ's taxonomy: helping a colleague (altruism), doing extra without being asked (civic virtue), not keeping score (sportsmanship). The reflection affirms this framing explicitly: *discretionary effort is the hardest thing to sustain and the most consequential thing you can offer.*

**Self-Transcendence (Maslow, 1969):** Maslow's largely neglected 8th need — above self-actualization — is the capacity to orient one's energies outward toward something beyond the self. The Axis 3 structure is built on this: the options progress from a radius of 1 (just me) to a radius of N (the end user), and the reflection for the altrocentric path explicitly invokes this framework.

**Perspective-Taking (Batson, 2011):** The distinction between sympathy (feeling *for*) and perspective-taking (imagining the experience *of*) is why Axis 3's follow-up question asks what the *awareness* moved the employee to *do*. Pure emotional awareness that doesn't translate to action is sympathy. Perspective-taking tends to produce behavioral change. The question is designed to measure which one occurred.

## What I'd improve with more time

**Detect self-serving attribution bias.** The most psychologically interesting pattern is when someone answers Q1 with internal attribution ("I prepared well") but Q2 with external ("the situation had me"). A richer tree would detect this asymmetry and deliver a specific reflection about it — something like: "You take credit when things go well and find circumstances when they don't. That's worth noticing."

**Continuity across sessions.** The current tree treats each session as independent. With session history, the tree could surface patterns: "This is the third time this week you've described the day as frustrated. What's the underlying current?" The psychological depth of longitudinal reflection is categorically different from single-session reflection.

**Calibration questions.** Some employees will answer every question with the most virtuous option. A more robust tree might include a calibration question early — something that's designed to have no virtuous answer, just honest ones — to set the tone that this isn't a performance and gaming it produces nothing useful.

**The Axis 1 / Axis 2 connection is underexploited.** Someone who lands in external locus on Axis 1 but contribution on Axis 2 is actually exhibiting quiet strength — they're giving without feeling in control, which is harder than giving when you feel powerful. The current summary for `external+contribution+altrocentric` names this, but the reflections during the session don't build toward it. A richer tree would begin planting that framing in the Axis 2 questions for people coming from the external path.
