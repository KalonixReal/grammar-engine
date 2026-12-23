# Proposed evaluation protocol

1. Reproduce the grammar engine v9.7.5 release build and verify relevant artifact sizes and published external metrics. Document version, hardware, time and licence limits. Do not execute unfamiliar repository scripts until reviewed.
2. Separate public development examples, calibration cases and independently written sequestered test sets. Existing internal results are development evidence, not fresh held-out evidence. Keep new reference labels from engineering agents until testing.
3. Compare the existing rules-only cascade, an appropriately licensed compact public grammar system, and agent-engineered alternatives. If comparing agents directly, match tools, time and benchmark access; record model names and actual costs.
4. Evaluate CoNLL-2014 using the official M2 protocol and report precision and recall alongside F0.5. Evaluate separate clean-correct sentences and NZ/UK variants and record the proportion changed incorrectly. Add independent manual meaning-preservation review and quantify latency, size and peak RAM.
5. Require an offline deployment check: in a clean browser profile without network, evaluate functionality and verify that edits, offsets, undo, and asynchronous suggestions work as expected. No private writing or credentials.
6. If a candidate improves one metric at another's expense, record the tradeoff rather than cherry-picking. State data or runtime limitations, all tested designs, and failed experiments.
7. Advanced-agent question: can sustained software-engineering search improve an already iterated hybrid grammar system across the measured constraints? Test only within authorized access conditions. No distillation from restricted model outputs, unauthorized model training or bypass of usage restrictions.

## Public methodology links

https://www.comp.nus.edu.sg/~nlp/conll14st.html
https://aclanthology.org/W19-4406/
https://openai.com/index/voyager/
