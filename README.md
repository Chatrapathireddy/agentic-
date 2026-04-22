# The Daily Reflection Tree

An end-of-day employee reflection tool built as a deterministic decision tree.
**No LLM at runtime.** Same answers always produce the same conversation.

---

## Structure

```
/tree/
  reflection-tree.json    ← The tree data (Part A — primary deliverable)
  tree-diagram.md         ← Mermaid diagram + node inventory

/agent/
  agent.py                ← CLI runner (Part B — Python, no dependencies)

/transcripts/
  persona-1-transcript.md ← Victim / Entitled / Self-centric path
  persona-2-transcript.md ← Victor / Contributing / Altrocentric path

write-up.md               ← Design rationale (psychology, branching decisions)
README.md                 ← This file
```

---

## Reading the tree (Part A)

Open `tree/reflection-tree.json`. Every conversation path is traceable by following the data.

**Node types:**

| Type | Behavior |
|------|----------|
| `start` | Auto-advances; no input |
| `question` | Shows options; employee picks one; records `answer` in state |
| `decision` | Internal routing; evaluates `rules` against state; invisible to employee |
| `reflection` | Shows insight; employee presses Enter |
| `bridge` | Transition text; auto-advances |
| `summary` | End synthesis; selects from 8 `summaryReflections` based on axis combination |
| `end` | Closes session |

**How decisions route:**

Two condition types are used:

```json
{ "type": "answer_in", "nodeId": "OPENING_Q", "values": ["Energized", "Productive"] }
→ true if state.answers["OPENING_Q"] is in values

{ "type": "axis_dominant", "axis": "axis1", "pole": "internal" }
→ true if state.signals.axis1.internal > state.signals.axis1.external
```

**How signals accumulate:**

Each question option carries an `optionSignals` entry. When an employee picks an option, the agent calls `state.signals[axis][pole] += 1`. After both Axis 1 questions, the dominant pole determines the reflection branch.

**How text interpolates:**

Reflection and summary nodes use `{PLACEHOLDER}` syntax:

```
{OPENING_Q.answer}     → the string the employee chose at that node
{axis1.dominant}       → "internal" or "external" based on accumulated signals
{summary_reflection}   → resolved from summaryReflections[key] in the SUMMARY node
```

**The 8 summary combinations:**

| axis1 | axis2 | axis3 | Reflection tone |
|-------|-------|-------|-----------------|
| internal | contribution | altrocentric | Full affirmation, one growth layer |
| internal | contribution | selfcentric | Strong base, widen the radius |
| internal | entitlement | altrocentric | Owns actions, watches the scoreboard |
| internal | entitlement | selfcentric | Navigated well, invitation to shift giving |
| external | contribution | altrocentric | Quiet strength — gave without control |
| external | contribution | selfcentric | Gave more than took, agency available |
| external | entitlement | altrocentric | Outward thought + agency thread for tomorrow |
| external | entitlement | selfcentric | Compassionate challenge; one forward question |

---

## Running the agent (Part B)

**Requirements:** Python 3.10+ only. No third-party packages.

```bash
python agent/agent.py
# or specify the tree path explicitly:
python agent/agent.py tree/reflection-tree.json
```

The agent will:
1. Load `reflection-tree.json`
2. Walk nodes one at a time
3. Prompt you to pick a numbered option at each question
4. Silently route through decision nodes
5. Display reflections with a pause for Enter
6. Show your session summary at the end

Exit early with `Ctrl+C`.

---

## Tree metrics

| Metric | Count | Minimum |
|--------|-------|---------|
| Total nodes | **30** | 25 |
| Question nodes | **11** | 8 |
| Decision nodes | **8** | 4 |
| Reflection nodes | **6** | 4 |
| Bridge nodes | **2** | 2 |
| Summary nodes | **1** | 1 |
| Options per question | **4** | 3–5 |
| Axes covered | **3** | 3 |

---

## Design philosophy

> "The tree is the product. The LLM is the power tool."

I used Claude and Gemini extensively during design:
- To roleplay employee personas at different points on each spectrum
- To challenge whether question options were genuinely distinguishable
- To probe the psychological literature on Rotter, Dweck, Organ, Maslow, and Batson
- To iterate on reflection language (especially the "no moralizing" constraint)

But the tree itself makes no API calls. Given the same answers, it produces the same conversation every time. That's the point: predictability and auditability are what make a daily reflection tool trustworthy.

See `write-up.md` for full design rationale.
