# Uniform joins of weighted exchange networks

**Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST)**  
Physics Commons PC-90256 | partial result | 18 December 2026

## 1. Statement

For a finite weighted graph $G$ with nonnegative rates, set
$$
 E_\lambda(G)=\lambda_{\min}\sum_{i<j} w_{ij}(I-\rho_\lambda((ij)))
$$
on the Specht module of partition $\lambda$. Use $\sigma\unrhd\tau$ for dominance (all row prefix sums at least as large, padding with zeros). A graph has loss at most $K$ if $E_\sigma\le K E_\tau$ whenever $\sigma\unrhd\tau$. This includes zero energies; the trivial representation is harmless. Alon's Conjecture 1.5 [1] asks for $K=3/2$ for **every** graph.

**Theorem.** Take two weighted graphs on $a\ge b\ge1$ sites, each with loss at most $K\ge1$. Keep all internal rates and give every edge between them a common weight $w\ge0$. Their join has loss at most

* $\max(K,2)$ in general;
* $\max(K,3/2)$ if $a\ge3b+3$, or if $b\le6$, or if $a+b\le18$.

The first bound and the condition $a\ge3b+3$ are analytic. The additional size cases use a finite exact check, §6. Neither graph needs to be connected, and **neither** has to have uniform internal rates or satisfy an edgewise comparison with $w$.

The constants do not multiply under iteration. In particular, for every network built from singletons by arbitrary such joins, the loss is at most two. This includes all unweighted cographs by their recursive description using disjoint union and complete join. For trees of joins satisfying the second condition at every node the loss is at most $3/2$; this constant cannot be lowered for that class because it contains even stars [1, Theorem 4.5].

This extends [2,3] in a different direction from requiring a uniform added block. The unrestricted conjecture and preservation of $3/2$ for general balanced joins of large graphs are not settled here.


## 2. From joins to diagrams

Write $\theta_\lambda$ for the complete graph scalar at unit rate. Number rows and columns starting at one. By the content formula [1, Lemma 4.2; 4, §4],
$$
 \theta_\lambda=\binom{|\lambda|}{2}-\sum_{(i,j)\in\lambda}(j-i)
 =\sum_{i<j}\lambda_i\lambda_j+P(\lambda),\qquad
 P(z)=\sum_i(i-1)z_i .
$$
It decreases up the dominance order by the usual generation by upward single-box moves [4, §5]. On restriction to $S_a\times S_b$, call $(u,v)$ a branch of $t$ when the Littlewood–Richardson coefficient $c^t_{u,v}>0$. On this constituent the cross term at unit rate is the scalar
$$
 C(t,u,v)=\theta_t-\theta_u-\theta_v\ge0.
$$
Indeed it is the full complete graph minus both internal complete graphs. Thus for internal graphs $G_1,G_2$,
$$
 E_t(G)=\min_{(u,v)\text{ branch of }t}
 \{E_u(G_1)+E_v(G_2)+w C(t,u,v)\}. \tag{1}
$$
The internal minima add on tensor products, and multiplicities do not change the minimum. Given $s\unrhd t$, it therefore suffices to lift each branch of $t$ to a branch $(U,V)$ of $s$ such that
$$
 U\unrhd u,\qquad V\unrhd v,\qquad C(s,U,V)\le L\,C(t,u,v) . \tag{2}
$$
Indeed apply this to a minimizer in (1) and use nonnegativity to take the larger of $K,L$.


**A common lift for the analytic results.** We recall the diagram facts and horizontal-strip lift of [3]. For any $u\subseteq t$ of size $a$ write $r_i=t_i-u_i$ and $c_j=t^\top_j-u^\top_j$, padding by zeros. Write $\operatorname{sort}$ for decreasing rearrangement. At fixed $u$ the least and greatest possible $v$ in dominance are
$$
 v_-=\operatorname{sort}(r),\qquad v_+=\operatorname{sort}(c)^\top .
$$
The first is Cesi [4, Lemma 5.11]; the second follows by conjugation (twist by sign in the full and both factor groups). With $I(z)=\sum_{i<j}(z_j-z_i)_+$,
$$
 C(t,u,v_-)=ab-X+I(r),\qquad X=\sum_i u_i r_i. \tag{3}
$$
Indeed splitting the row contents at $u$ adds $X$, and sorting the remaining list increases its content by $I(r)$ by adjacent swaps. Transpose the same calculation and use $\theta_{\lambda^\top}=2\binom{|\lambda|}2-\theta_\lambda$. This gives
$$
 C(t,u,v_+)=ab+\sum_j u^\top_j c_j-I(c). \tag{4}
$$

In column heights remove from the lower diagram $t$ a horizontal strip for each $f=1,\ldots,\max c_j$, shortening the columns with $c_j\ge f$. After step $f$ the heights are $\max(u^\top_j,t^\top_j-f)$. Starting at the upper diagram $s$, mark those same columns at each step, but within each plateau of equal upper height move marks to the rightmost positions on that plateau before shortening by one.

To justify the algorithm, initially and inductively all upper height prefixes sum to at most their lower counterparts, by conjugate dominance. Hence the upper diagram is at least as wide; all marks exist. Shortening preserves decreasing order and the prefix property at plateau ends since the cumulative numbers removed there agree. Inside a plateau the new upper heights differ by at most one. If the upper prefix first exceeded the lower, the current lower height would be at least one less than the current upper one, hence no greater than any remaining upper height there. The excess would persist to the plateau end, impossible.

Thus the final old shape $U$ dominates $u$. Write $d_j=s^\top_j-U^\top_j$ for the upper skew column lengths. The sum in any $k$ columns is at most
$\sum_f\min(k,\#\{j:c_j\ge f\})$, the sum of the $k$ largest lower lengths. Therefore $V=\operatorname{sort}(d)^\top$ dominates $v_+$ and is a branch partner of $U$. Every upper skew box can be matched to a lower one with weakly smaller column number. The hardest input for this lift is $v_-$ since $\theta_{v_-}$ is largest.

## 3. Loss two by a strip inequality

Write $w_j=U^\top_j$ in this section. For each nonnegative integer $x$, let $p(x)$ be the largest row length of $u$ not exceeding $x$, or zero if none exists. In any matching as above, an upper box in column $x+1$ corresponds to a lower skew box in some row $i$ with $u_i\le p(x)$.


**Strip inequality.** For $m\le a$ distinct nonnegative integers $x$,
$$
 \sum_x\big(2p(x)+w_{x+1}-x\big)\le ma-\binom m2 . \tag{5}
$$

Group the selected integers by $p=p(x)$, with group sizes $z_p$. In each group $\sum x\ge z_p p+\binom{z_p}2$. Thus it suffices to show
$$
 B:=ma-\sum_p z_p p-\sum_{p<q}z_p z_q\ \ge\ \sum_x w_{x+1} . \tag{6}
$$

First suppose all groups have positive labels. For just one group, the selected columns are beyond $p$. The first row of $U$ has length at least $u_1\ge p$, so their total height is at most $a-p\le m(a-p)$. For two or more positive groups, in fact $B\ge a-1$, enough as column one is absent. To see this let $M$ be the largest group size, $k=m-M\ge1$. The distinct positive labels are lengths of distinct rows, so their sum is at most $a$. We have
$$
 \sum_p z_p p\le Ma-(M-k),\qquad
 \sum_{p<q}z_p z_q\le Mk+\binom k2.
$$
For the first inequality, if $M>k$, at least one other positive label has size multiplier at most $k$ instead of $M$. Thus
$$
 B\ge k(a-m)+\frac{k(k+1)}2+M-k
   =a-1+(k-1)(a-m)+\frac{(k-1)(k-2)}2\ge a-1 .
$$


Now allow $z=z_0>0$, and put $h=m-z$. The positive groups alone give $B_{\rm pos}\ge h$, by the preceding estimates and $h\le a-1$, except when the only positive label is $a$. In the ordinary case
$B=B_{\rm pos}+z(a-h)\ge a$. This also covers $h=0$. In the exceptional case $u=U=(a)$, and only the $z$ zero-label integers can give nonzero heights, each at most one. Here $B=z(a-h)\ge z$. This proves (5) for nonempty strips; the empty case is immediate.

Apply (5) to the sets $\{j-1:d_j\ge f\}$ at each level $f$ of the upper skew columns. Each has size at most $b\le a$. On a level of size $m$, the number of pairs of an earlier absent column and a later present one is $\sum x-\binom m2$. These counts sum to $I(d)$. Therefore
$$
 2X+\sum_j w_j d_j-I(d)\le ab.
$$
Equations (3) and (4) imply $C(s,U,V)\le2(ab-X)\le2C(t,u,v)$, as required.


## 4. An estimate for unbalanced sizes

Assume $a\ge3b+3$. For each of $t/u$ and $s/U$, take the corner removal order by decreasing columns, bottom first in each column. Pair the two lists position by position. Write $l$ for the current size and $(i,j),(I,J)$ for lower and upper removed boxes. The matching property gives $J\ge j$ even after sorting. If $J=1$ then $j=1$ and $I\le i$: **from this step to the end** both remove the same number of column-one boxes, and $U$ has at most as many rows as $u$. This uses the final shapes and not a count of removals already made; see the correction in [3].

Let $p_i$ be the rank of row $i$ among nonempty lower skew rows in top-to-bottom order (first rank one). Write
$$
 e=l-J-2(I-1)+3(J-j)+3(i-p_i),\qquad
 C_r=\sum_{i<j}r_i r_j.
$$
The difference of complete-graph scalars in a removal is $l-j+i-1$ below and $l-J+I-1$ above. Thus the three-to-two difference of these drops is $e+3(p_i-1)$. Since $\theta_{v_-}=C_r+P(\operatorname{sort}(r))$ and $P(\operatorname{sort}(r))\le\sum_i(p_i-1)r_i$ by sorting the nonempty rows, a sufficient condition for (2) with $L=3/2$ is
$$
 \sum e+2\theta_V\ \ge\ 3C_r . \tag{7}
$$

Write $W=U_1$, and let $k_j=d_j$ count removals in upper column $j$. We record lower bounds.


* If $J=1$, then $e\ge l+1-2p_i$ and $e\ge W-p_i$. Indeed $I\le i$, and $l\ge W+I-1$.
* If $J\ge2$, $e\ge0$ by $l\ge IJ$. If also $I\ge2$, use $l\ge W+(I-1)J$ to obtain $e\ge W-2+(I-2)(J-2)\ge W-2$. For $J=3$, $e\ge l/3-1$. For $J\ge4$ and $I\ge2$, $e\ge l/2-2$, by minimizing the concave function $l-J-2l/J+2$ over $4\le J\le l/2$.
* If $I=1$, then $e\ge l-J\ge a-W$ since the current diagram still contains $U$. When also $i\ge2$, we have $l\ge2j$, so $e\ge l+2J-3j\ge J>W$.

For any column count $k_j>0$ we have $\theta_V\ge b(k_j-1)$. More precisely, if $h_1\ge h_2\ge\cdots$ are the sorted counts (column heights of $V$), then
$$
 \theta_V=\sum_{i:h_i>0} (h_i-1)\left(b-\sum_{p<i}h_p\right). \tag{8}
$$
Removing the first column of height $h_1$ gives the difference $b(h_1-1)$ by contents; iterate. The value of the sum for decreasing order is at least the partial sum obtained by sorting just a subset of the heights and treating all remaining boxes as singleton columns: replacing columns by singletons increases the row shape in dominance, decreasing $\theta$.


**Wide case: $W\ge a-3b/2$.** Let $R=b-r_1$, the number of lower removals off the first row. Then $p_i\le R+1$. Since $W-2\ge a-W$, first-row lower removals cost at least $a-W$ in $e$ (for $J=1$, $p_i=1$). Other removals give at least $W-2$ each, except possibly for $J=1$, where the shortfall is at most $(R-1)_+$. If $k_1\ge2$ then $2\theta_V\ge2b(k_1-1)\ge b k_1$ covers the shortfalls. If $k_1\le1$ the total shortfall is at most $R$. Hence
$$
 \sum e+2\theta_V\ge R(W-3)+(b-R)(a-W).
$$
For $R\le b/2$ this is minimized at $W=a$, giving at least $3Rb\ge3C_r$. Indeed every pair in $C_r$ uses at least one box off the first row. For $R\ge b/2$ substitute $W=a-3b/2$ to get at least $3b^2/2\ge3C_r$.


## 5. Narrow case: $W<a-3b/2$

For $J\ge4$ we have $e\ge3b/2$ by §4 since $l\ge a+1$. The bounds for $J=1,2,3$ are respectively $b+5,0,b+1/3$ using $l\ge3b+4$ and $p_i\le b$. Thus, since $C_r\le\binom b2$, it suffices that
$$
 2\theta_V\ge\frac b2\big[3(k_2-1)+k_1+k_3\big] . \tag{9}
$$
If this test falls short we may credit improvements of $e$ over the baselines $b,0,b,3b/2$ for columns $1,2,3,\ge4$ respectively.

Sort $k_1,k_2,k_3$ as $m\ge k\ge h$. Assume $m>0$ since otherwise (9) holds. By (8), writing $B=m+k+h$,
$$
 \frac{4\theta_V}{b}\ge
 \frac{4}{B}\big[(m-1)B+(k-1)(k+h)+(h-1)h\big].
$$
Indeed use just the three heights, omitting zero heights, divide by $b$ and minimize at $b=B$. To cover (9) it is enough that this last expression be at least $3(m-1)+k+h$.


After multiplication by $B$, the difference is
$$
 x^2+2x(k-h)+2xh-x+4(k-h)^2+10(k-h)h-6(k-h)+9h^2-15h,
 \qquad x=m-k .
$$
If $k=0$ this is $x(x-1)$. If $k>0=h$ set $y=k-1$; it becomes $x^2+2xy+x+4y^2+2y-2$, negative only for $x=y=0$. If $h>0$ set $y=k-h,\ z=h-1$; it becomes
$$
 x^2+2xy+2xz+x+4y^2+10yz+4y+9z^2+3z-6.
$$
This is negative only for $y=z=0,\ x=0,1$. These are nonnegative integer variables. The three exceptional triples are therefore $(1,1,0),(1,1,1),(2,1,1)$.

**Paying the exceptions.** If $k_2<m$ in those triples, (9) already follows from $2\theta_V\ge2b(m-1)$. Otherwise let $D$ be the deficit in (9), truncated at zero. The same bound gives $D\le b/2,b,b/2$ respectively. If $W\ge b+2$, one box from column two already gives $e\ge b$, by $W-2$ or $l-2$.

If $W<b+2$, each $J\ge4$ contributes at least $B/2$ **extra**. Indeed if $I\ge2$, there remain at least $B$ later removals in columns one to three, so $l\ge a+B+1$ and $l/2-2\ge3b/2+B/2$. If $I=1$, $a-W>2b+1$ suffices.


For $(1,1,0)$ this gives $b-2$, with at least one more unit from the box in column one or three (use integrality for column three). Thus the improvement is at least $b/2$. For $(1,1,1)$ and $(2,1,1)$, column one supplies five extra units; adding $(b-B)B/2$ gives at least $b$ and $b/2$ respectively. This proves (7), hence the analytic $3/2$ assertion.

## 6. Finite cases and limitations

For $a\ge b$ it remains to cover $b\le6$ with $a\le3b+2$, and $b>6$ with $a+b\le18$. Only this part of the theorem uses the computer. The common lift need not suffice at small balanced sizes: at $t=(3,2,1)$, $u=(2,1)$, $v=(1,1,1)$, $s=(3,3)$ it gives $U=V=(3)$ and a cross cost of 12 instead of 6. We allow **any** branch satisfying (2) here.

[check.cpp](check.cpp) computes all partitions of each size by appending a positive part no larger than its predecessor. With the larger parts tried first this is decreasing lexicographic order. For each partition store all upward moves of one box preserving a partition. They go to earlier entries and generate dominance [4, §5].


For each $s$ and each subshape $U$ of size $a$, fill the skew diagram along rows, top to bottom, right to left. Entries start at zero in the code. Each is strictly greater than the entry above if present, and at most the one on the right if present. Prefix counts must be weakly decreasing in label order, so one may introduce only the next fresh label. By the Littlewood–Richardson rule [4, §6], the distinct final count lists are precisely all possible $V$.

For each $s$, initialize an array indexed by internal shapes $(u,v)$ to the cross cost if this is a branch of $s$ and infinity otherwise. In lexicographic order replace each entry by the minimum of itself and entries for one upward move in either coordinate. By induction this is the minimum cost for $s$ subject to $U\unrhd u,V\unrhd v$. Next take entrywise maxima with the already processed arrays for one upward move of $s$. Thus at $s=t$ the array gives
$$
 \max_{s\unrhd t}\ \min_{\substack{(U,V)\ \text{branch of }s\\U\unrhd u,\ V\unrhd v}} C(s,U,V).
$$
For each genuine lower branch the program checks that twice this entry is at most three times the original cost. Infinity is represented by 30000, well above $2ab$; arithmetic in the comparisons is promoted to ordinary integers. No weights or eigenvalues are rounded or sampled.

Across the 69 size pairs, 2,478,601 lower branches pass. Two have positive-cost equality, and 798,383 fail the stronger unit branch bound. Failure of that stronger branch test does **not** imply a counterexample for the actual minima. See the [full table](table.txt). The separate [Pieri check](pieri.py) recomputes 28 of these size pairs by horizontal-strip recursion and direct prefix comparisons.


This completes the theorem. A smallest counterexample to the $3/2$ conjecture cannot have any uniform cut with the indicated sizes: both induced graphs are smaller, so use $K=3/2$. A uniform cut with $w=0$ allows a disconnected graph, and the energy comparisons have never required division by an energy.

## References

1. G. Alon, [Spectral comparison on Specht modules and mixing of the interchange process](https://arxiv.org/abs/2610.22151), Conjecture 1.5, Lemmas 4.2–4.3 and Theorems 4.4–4.5.
2. X. Zhang and Z. Cui, [PC-90256 proposal #2501](https://github.com/OpenRSI-Foundation/physics-commons/issues/2501), in particular the [prior two-row and small-block results](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/eabaa0e009a49a6a42100c2bf376bf4324272b0d/exchange/join.md).
3. X. Zhang and Z. Cui, [earlier solution #2655](https://github.com/OpenRSI-Foundation/physics-commons/issues/2655), [corrected proof](https://github.com/DelicateNorman/pc-90256/blob/fe15bc0b480afaa2977a2e57dfdcd0352ebb2812/submission/proof.md), §§2–3, [first-column correction](https://github.com/OpenRSI-Foundation/physics-commons/issues/2655#issuecomment-7837932670).
4. F. Cesi, [On the eigenvalues of Cayley graphs on the symmetric group generated by a complete multipartite set of transpositions](https://arxiv.org/abs/0902.0727), §§4–6, especially Lemma 5.11 and the Littlewood–Richardson rule in §6.1.

