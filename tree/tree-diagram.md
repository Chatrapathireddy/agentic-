# Reflection Tree — Visual Diagram

## Full Branching Structure

```mermaid
flowchart TD
    START([◈ START\nGood evening...]) --> OPENING_Q

    OPENING_Q{{"OPENING_Q\nOne word for today?\n[Energized|Productive|Mixed|Drained|Frustrated]"}}

    OPENING_Q -->|Energized / Productive / Mixed| A1_Q1_HIGH
    OPENING_Q -->|Drained / Frustrated| A1_Q1_LOW

    A1_Q1_HIGH{{"A1_Q1_HIGH\nWhat made it work?\n[Prepared|Adapted|Luck|Team]"}}
    A1_Q1_LOW{{"A1_Q1_LOW\nWhere did attention go?\n[Control|Retry|Others|Stuck]"}}

    A1_Q1_HIGH -->|Prepared / Adapted — internal| A1_Q2_INT
    A1_Q1_HIGH -->|Luck / Team — external| A1_Q2_EXT
    A1_Q1_LOW  -->|Control / Retry — internal| A1_Q2_INT
    A1_Q1_LOW  -->|Others / Stuck — external| A1_Q2_EXT

    A1_Q2_INT{{"A1_Q2_INT\nWhat did you do when\nthings went off-plan?\n[Changed|Asked|Pushed|Derailed]"}}
    A1_Q2_EXT{{"A1_Q2_EXT\nWas there more influence\nthan you realized?\n[Yes-sooner|Yes-responded|Maybe|No]"}}

    A1_Q2_INT -->|axis1 dominant=internal| A1_R_INT
    A1_Q2_INT -->|axis1 dominant=external| A1_R_EXT
    A1_Q2_EXT -->|axis1 dominant=internal| A1_R_INT
    A1_Q2_EXT -->|axis1 dominant=external| A1_R_EXT

    A1_R_INT[/"✦ A1_REFLECTION_INT\nYou stayed in the\ndriver's seat today."/]
    A1_R_EXT[/"✦ A1_REFLECTION_EXT\nToday felt like it was\nhappening to you..."/]

    A1_R_INT --> BRIDGE_1_2
    A1_R_EXT --> BRIDGE_1_2

    BRIDGE_1_2>"⟶ BRIDGE_1_2\nNow: not how you handled things\nbut what you gave."]

    BRIDGE_1_2 --> A2_Q1

    A2_Q1{{"A2_Q1\nHow much effort did\nyou extend today?\n[Beyond|Expected|Held back|Frustrated]"}}

    A2_Q1 -->|Beyond / Expected| A2_Q2_CONTRIB
    A2_Q1 -->|Held back / Frustrated| A2_Q2_ENTIT

    A2_Q2_CONTRIB{{"A2_Q2_CONTRIB\nWhat drove the effort?\n[Work needed|Counted on|Grow|Noticed]"}}
    A2_Q2_ENTIT{{"A2_Q2_ENTIT\nWhat did you do with\nthe imbalance feeling?\n[Let go|Named it|Pulled back|Waited]"}}

    A2_Q2_CONTRIB -->|axis2 dominant=contribution| A2_R_CONTRIB
    A2_Q2_CONTRIB -->|axis2 dominant=entitlement| A2_R_ENTIT
    A2_Q2_ENTIT   -->|axis2 dominant=contribution| A2_R_CONTRIB
    A2_Q2_ENTIT   -->|axis2 dominant=entitlement| A2_R_ENTIT

    A2_R_CONTRIB[/"✦ A2_REFLECTION_CONTRIB\nYou were thinking about\nwhat you gave today..."/]
    A2_R_ENTIT[/"✦ A2_REFLECTION_ENTIT\nWanting to be seen\nisn't wrong. But..."/]

    A2_R_CONTRIB --> BRIDGE_2_3
    A2_R_ENTIT   --> BRIDGE_2_3

    BRIDGE_2_3>"⟶ BRIDGE_2_3\nOne last lens: whose day\nwere you carrying?"]

    BRIDGE_2_3 --> A3_Q1

    A3_Q1{{"A3_Q1\nWhose experience were\nyou most aware of?\n[Mine|Team|Colleague|Customer]"}}

    A3_Q1 -->|Mine| A3_Q2_SELF
    A3_Q1 -->|Team / Colleague / Customer| A3_Q2_OTHER

    A3_Q2_SELF{{"A3_Q2_SELF\nWas anyone having\na harder time than you?\n[Checked in|Too wrapped|Didn't notice|Probably not]"}}
    A3_Q2_OTHER{{"A3_Q2_OTHER\nWhat did awareness\nmove you to do?\n[Helped|Adjusted|Noticed|Wanted to]"}}

    A3_Q2_SELF  -->|axis3 dominant=altrocentric| A3_R_ALTRO
    A3_Q2_SELF  -->|axis3 dominant=selfcentric| A3_R_SELF
    A3_Q2_OTHER -->|axis3 dominant=altrocentric| A3_R_ALTRO
    A3_Q2_OTHER -->|axis3 dominant=selfcentric| A3_R_SELF

    A3_R_SELF[/"✦ A3_REFLECTION_SELF\nToday was mostly\nyour story..."/]
    A3_R_ALTRO[/"✦ A3_REFLECTION_ALTRO\nYou held others in\nyour awareness..."/]

    A3_R_SELF  --> SUMMARY
    A3_R_ALTRO --> SUMMARY

    SUMMARY[["◈ SUMMARY\n8 possible reflections\nbased on axis combination"]]
    SUMMARY --> END

    END([◈ END\nSee you tomorrow.])

    %% Styling
    classDef startEnd fill:#0e4d4d,color:#fff,stroke:#0e4d4d
    classDef question fill:#1a3a5c,color:#cde,stroke:#336699
    classDef reflection fill:#3d2b00,color:#ffd,stroke:#996600
    classDef bridge fill:#2d1a4d,color:#dce,stroke:#663399
    classDef summary fill:#1a4d2e,color:#cfd,stroke:#336644

    class START,END startEnd
    class OPENING_Q,A1_Q1_HIGH,A1_Q1_LOW,A1_Q2_INT,A1_Q2_EXT,A2_Q1,A2_Q2_CONTRIB,A2_Q2_ENTIT,A3_Q1,A3_Q2_SELF,A3_Q2_OTHER question
    class A1_R_INT,A1_R_EXT,A2_R_CONTRIB,A2_R_ENTIT,A3_R_SELF,A3_R_ALTRO reflection
    class BRIDGE_1_2,BRIDGE_2_3 bridge
    class SUMMARY summary
```

## Node Inventory

| # | ID | Type | Axis |
|---|-----|------|------|
| 1 | START | start | — |
| 2 | OPENING_Q | question | — |
| 3 | OPENING_DECISION | decision | — |
| 4 | A1_Q1_HIGH | question | 1 |
| 5 | A1_Q1_LOW | question | 1 |
| 6 | A1_DECISION_1 | decision | 1 |
| 7 | A1_DECISION_1B | decision | 1 |
| 8 | A1_Q2_INT | question | 1 |
| 9 | A1_Q2_EXT | question | 1 |
| 10 | A1_DECISION_FINAL | decision | 1 |
| 11 | A1_REFLECTION_INT | reflection | 1 |
| 12 | A1_REFLECTION_EXT | reflection | 1 |
| 13 | BRIDGE_1_2 | bridge | 1→2 |
| 14 | A2_Q1 | question | 2 |
| 15 | A2_DECISION_1 | decision | 2 |
| 16 | A2_Q2_CONTRIB | question | 2 |
| 17 | A2_Q2_ENTIT | question | 2 |
| 18 | A2_DECISION_FINAL | decision | 2 |
| 19 | A2_REFLECTION_CONTRIB | reflection | 2 |
| 20 | A2_REFLECTION_ENTIT | reflection | 2 |
| 21 | BRIDGE_2_3 | bridge | 2→3 |
| 22 | A3_Q1 | question | 3 |
| 23 | A3_DECISION_1 | decision | 3 |
| 24 | A3_Q2_SELF | question | 3 |
| 25 | A3_Q2_OTHER | question | 3 |
| 26 | A3_DECISION_FINAL | decision | 3 |
| 27 | A3_REFLECTION_SELF | reflection | 3 |
| 28 | A3_REFLECTION_ALTRO | reflection | 3 |
| 29 | SUMMARY | summary | — |
| 30 | END | end | — |

**Total: 30 nodes**
- Question nodes: 11 ✓ (min: 8)
- Decision nodes: 8 ✓ (min: 4)
- Reflection nodes: 6 ✓ (min: 4)
- Bridge nodes: 2 ✓ (min: 2)
- Summary: 1 ✓

## Possible Conversation Paths

The tree has **8 distinct terminal reflection combinations** (2 × 2 × 2 for the three binary axes), each producing a unique summary. There are more unique paths through question sequences, since routing to INT vs EXT follow-up questions differs.

Unique paths through the full tree: **8 core paths × 2 question-level variants** ≈ **16 distinct conversations**.
