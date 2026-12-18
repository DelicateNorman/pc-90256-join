# PC-90256 | Uniform joins of weighted exchange networks

**Partial result for expert review.** [Question #2501](https://github.com/OpenRSI-Foundation/physics-commons/issues/2501) · [Proof](proof.pdf) · [Source and references](submission/proof.md) · [Outputs](check_output.txt) · [Work log](log.md)

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions, 50% each for guidance and computational resources. Research, proof, implementation, verification and writing with OpenAI Codex (gpt-6.3-astra xhigh).

Give all edges between two graphs a common nonnegative rate. Leave both internal graphs untouched. If each graph has loss at most $K\ge1$ for the dominance comparison, the join has loss at most $\max(K,2)$. With sizes $a\ge b$, the bound improves to $\max(K,3/2)$ if $a\ge3b+3$, $b\le6$, or $a+b\le18$. No accumulation of factors occurs under iteration. In particular the loss is at most two on all cographs.

The first result follows from a strip estimate, the unbalanced one from paired box counts and the remaining finite cases from a min-max calculation on the exact Littlewood–Richardson support. This builds on the [prior block result](https://github.com/OpenRSI-Foundation/physics-commons/issues/2655) with its [correction](https://github.com/OpenRSI-Foundation/physics-commons/issues/2655#issuecomment-7837932670), [Alon](https://arxiv.org/abs/2610.22151) and [Cesi](https://arxiv.org/abs/0902.0727). The $3/2$ conjecture for all graphs remains open here.

## Reproduce the finite extension

No official checker. The analytic parts require no computation. For the additional ranges in §6 use C++17 (tested with g++ 13.3.0). Run at the repository root:

~~~sh
g++ -std=c++17 -O2 -Wall -Wextra -pedantic submission/check.cpp -o join_check
./join_check > replay.txt
diff -u submission/table.txt replay.txt
~~~

Require successful exits and an exact match with [the complete output](submission/table.txt). The checker computes the table from scratch; it reads no input and uses no external libraries. Costs count branches, not graphs: the inequalities apply to arbitrary real nonnegative weights under the stated hypotheses.

## Additional diagnostics

Python 3.12.3, standard library only. The dimension and control checks also use g++.

~~~sh
python3 -IBS submission/pieri.py
python3 -IBS submission/dimensions.py
python3 -IBS submission/strips.py
python3 -IBS submission/controls.py
~~~

Pieri recursion and direct dominance comparisons independently check all table rows with $a+b\le12$. The dimension audit compares tableau multiplicities with restriction and induction dimensions on the full range. The strip tests probe the analytic inequalities. Three temporary damaged versions of the checker must reject their test cases. None of these optional tests replaces the mathematical proof or the finite calculation.

[Selected UTC session events](trace/actions.jsonl) include development, failed alternatives, draft code, proofs and output excerpts. Action descriptions are edited, outputs abridged, private context and unrelated work omitted. Intermediate excerpts are not standalone programs. Empty output denotes no retained text.

Text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0).
