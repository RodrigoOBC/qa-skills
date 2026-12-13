# Selecting representative examples

Start with an example that demonstrates the rule. Change one relevant fact at a time: who acts, the initial state, the value, timing, or prior events.

| Signal in the source | Technique | Coverage decision |
| --- | --- | --- |
| Inputs treated alike | Equivalence partitions | Pick one per distinct class. Two rejection reasons matter separately if the customer must know the reason. |
| Amount, date, or count threshold | Boundary values | Compare below, at, and above the limit at the documented precision. Ask about missing units or inclusivity if they affect the outcome. |
| Several conditions determine one result | Decision table | Isolate each decisive condition. Check overlaps for precedence; flag conflicting or undefined outcomes. |
| History, ordering, or repeated actions | State transitions | Compare the same event in relevant starting states. Include prohibited transitions and unchanged state only when supported. |
| Many independent factors with interaction risk | Pairwise selection | Cover relevant pairs instead of every permutation. Keep explicit multi-factor rules intact. |
| Alternate paths or failures | Exception analysis | Check the documented consequence for each affected actor, including any required explanation or preserved value. |

Use only techniques that add coverage. A rule saying “if X, then Y” does not by itself determine the outcome without X. Distinguish illustrative inputs from policy: a cart value can be sample data; a minimum purchase amount needs a source. If the source names a minimum but leaves equality unspecified, ask whether the exact minimum qualifies.

## Optional variant map

Use when grouping or omitting combinations would otherwise hide a decision. Omit the map if the scenarios or findings already make coverage clear.

| Source | What changes | Distinct effect or risk | Decision |
| --- | --- | --- | --- |
| [criterion] | [condition or state] | [observable difference] | [scenario ID, outline row, or review finding] |
| [criterion] | [equivalent input] | [same decision] | [covered by ID and why] |
| [criterion] | [unresolved case] | [what cannot be determined] | [question ID] |
