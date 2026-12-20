# Forcing the plane by summing over rail orders

**AP-007.9c.** Original proof by Persistent ([source version](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/0315ffce66638d6b55a286f697a8355ad56e6a16/research/foundations-rebuild/forcing-the-plane-by-summing-over-rail-orders.md)); independently reviewed and clarified by Euler’s team. We prove existence of a rational modular plane using the compression of internal wires in [OpenAI's *Arithmetic tensor geometry*](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2866-L3814). We replace the geometric activation and routing by [two tree substitutions](two-tree-substitutions-for-wires.md) and [AP-007.9b](routing-tagged-words-with-two-tree-rules.md). We give a direct rank argument for the iteration and a different diagonal proof at the end.

The main observation about the diagonal is that each small computation may use **its own ordering of the external rail intervals**. A common sum over the symmetric group erases the ordering, fixes the identity up to a known integer factor, and costs $o(E)$ bits for $E$ rails. The communication graph between the original factors can consequently be fixed before any computations are chosen. A second observation is that the bits describing the small control circuit can be fed back as ordinary data in intervals, without that circuit describing its own bits.

The proof below uses no programmable router of rail intervals, universal controller tracing its own instructions, or lower bound for a higher-dimensional frame. It retains substantial published ingredients. In particular this is **not** a proof independent of the compression argument. The new diagonal also works with a considerably weaker denominator bound.

## 1. The target and the inputs

All logs are binary. A rail has two independent open bits, one on the left and one on the right. Equality on $E$ rails is the matrix $I_{2^E}$. All ranks below are ordinary matrix ranks in characteristic zero. For an integer $z>0$ the two numerical errors at level $z$ mean a matrix in $2^z\mathbf Z$ and one bounded by $2^{-z}$ in absolute value, entrywise. We do not bound the magnitude of the first.

**Theorem.** A modular spectral plane exists over $\mathbf Q$. Consequently one can construct the blocked starting plane of [AP-007.8c](a-three-site-height-obstruction-over-the-base-field.md), and hence the laws of [AP-007.8d](construction-of-the-joint-prime-prices.md), using the ingredients specified here. This existence conclusion is already a consequence of the released flat theorem. We prove it by contradiction without invoking that theorem.

Assume that no such plane exists. The modular line exists, and all finite lists have tree metrics by the [metric reduction](the-plane-and-two-ranks-over-finite-rings.md#5-why-a-witness-gives-a-plane). Thus AP-007.9b applies. We use the notation and replication conventions of the [released construction](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2615-L2673). Let $h$ tend to infinity through powers of two. Put
$$
      V=2^h,\quad T=2^{(\log h)^4},\quad H=h^K,\quad
      P=V/h^A,\quad p=P/64,\quad e=TP,\quad E=Tp .
$$
Here $K,A$ are sufficiently large fixed integers, $K$ even. We have $E=V^{1+o(1)}$. A factor is a program of trivalent tables of $0,1,-1$ with $P$ external bits including $p$ rail pairs, of size at most $V$. Fixing the inputs leaves a signed sum over the remaining binary indices. We use $T$ identical factors, allowing their inputs to differ.

An $H$-fold replicated graph is given by a base graph with $H$ copies at each vertex. Each base edge matches copy numbers by XOR with a fixed mask. We allow bounded work on a descriptor and the copy number to specify a table. Call a power $h^{O(1)}$ basic if the exponent is independent of $K,A$ and of fixed numerical precisions. Constants and thresholds can depend on them.

We specify the two uses of published compression.

1. For the acceleration in §2 we use the [one compression step to exact tagged calls](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L3897-L4088) under absence of the plane. It uses the internal compression lemma, without the later activation, routing or controller. The size exponent saved is $a>0$, with $a<.001$.
2. For the diagonal we use the [compression lemma itself](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2935-L2989) on **one graph block**, with the same $a$. Here are the needed details. Let $S=Hs$ be the size bound with $s\ge V^{.9}$, $S\le V^{1.2}$, allowing degree four. Put
$$
        U_0=2^{\lfloor .05\log h\rfloor},\qquad Q=H/U_0,\qquad
        X_*=C_S S/2^N,\qquad 1\le N\le a\log h.
$$
   The graph has open intervals of $Q$ successive copies at each base leg. An external sum with $V^{o(1)}$ bits of settings can specialize pins, with a dyadic scalar of exponent at most $V^4$ in magnitude per setting. For $h\le z\le c_z X_*$ with $c_z$ fixed, compression gives a sum of signed task networks with exponents $j'$, to both numerical errors at level $z$. Its number of paths ignoring the scalars, over all settings per output entry, is at most $2^{X_*+o(X_*)}$. The task networks share at most $X_*+Sh^{-.01}$ bits of internal messages in each admitted plan. All legs of the same initial base vertex with the same interval number go to one task. The total work cap is $S h^{O(1)}$ and a task cap is at most $H h^{O(1)}$. The public reports, their verification and the generation of a task plan including the ports, lengths, assignments, headers and work caps use $s h^{O(1)}+V^{o(1)}$ bits and work. These powers are basic. There is a common dictionary of $V^{o(1)}$ bits. These properties hold with bounds on plans even if the tasks later reject. We use the varying-table case.

These inputs concern finite signed computations and their two errors. The choice of $K$ can be sufficiently large for both uses, independently of $A$.

## 2. Rank on a row of cells

We need the following version of [acceleration](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2675-L2704). Fix $0<\epsilon<a/10$. For the tensor $R$ of the $T$ factors one obtains a dyadic sum $\widehat R$ of size at most $e h^\epsilon$ in the following sense. There is one trivalent graph with replication $H$, its exterior pins bundled across $H$ factors at a time. Settings $\theta$ of length $V^{o(1)}$ specify its controls and an integer exponent $|j(\theta)|\le V^3$. Their validity, exponents and controls have Boolean circuits of size $V^{o(1)}$. The sum evaluates this one graph with those controls and multipliers $2^{j(\theta)}$. For each fixing of all nonrail pins,
$$
          R-\widehat R=C+G+L,\qquad
          \operatorname{rk} C\le2^{(1-\delta)E},                    \tag{1}
$$
where $\delta>0$ is fixed, $G,L$ are numerical errors at level $1000E$, and the entries of $C$ are dyadic of common denominator dividing $2^{e h^{O(1)}}$ with the exponent rounded up.

Here is the derivation, specifying the change in the [iteration of the published proof](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L4778-L5100). Choose $0<\kappa<\min(a/10,\epsilon/8)$. For a stage of size $Y$ between $e$ and $TV$ set $D=Yh^{-a}+e$. Input 1 gives size $O(Dh^\kappa\operatorname{polylog} h)$ with exact calls at $g_0=h-(A+10)\log h$ and numerical errors at level $2048E$. Stages consist of sums with short descriptors specifying products of identical configurable blocks, with powers of two as block counts and occupancies, as in the [definition of stages](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L3876-L3895).

Use AP-007.9b with $13/\log(1/t)<\kappa$. As in the [capacity and merging argument](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L4817-L4886), use
$$
       g_{i+1}=\lfloor t g_i\rfloor-b_0,\quad
       R_i=2^{g_i}w(g_i),\quad W_i=2^{13i}\lceil D h^{2\kappa}\rceil .
$$
Stop below $(\log h)^2$. Send delayed calls to the first later height at most $g_i^{1-d}$, or below the cutoff as in that argument. Total installed volume at a height is $O(W_i)$, and enabled volume is at most $W_i/16$. For clarity, cells merge a constant number of blocks cyclically in order of decreasing enabled count, so that no cell needs more than $1/8$ of its available parents. Take the constant merge divisor to be a power of two at least 16 times the fixed installed-capacity constant. With $r$ cells and $m=\lceil W_i/(rR_i)\rceil$, we have
$$
              W_i\le U_i=rmR_i\le2W_i,\qquad TR_i=o(e).
$$
Compact the enabled slots and use zero words and identity tags as fillers. The installed bound for the new calls is independent of the old installed constant. Enabled volume at the next height is at most $25U_i$ from these parents, plus $o(W_i)$ from delayed checks. The latter follows by geometric summation and the uniform little-oh bound. Thus the capacities propagate. The checked counts of AP-007.9b apply even on cutting out the new calls.

Here one can replace the geometric frame estimate by **two cuts per cell position**. Let $N_i$ be the reserve per parent in AP-007.9b. Form rows of $q$ cells, a power of two comparable to $W_i/E$ with a sufficiently large constant that $(q-1)E/r\ge m N_i$. Each cell has $E/r$ old rails. The row length is only polynomial in $h$, whereas even after all stage mergers $r=T\,2^{-O((\log h)^2)}$, so the power-of-two row partition is available. Place each of its $mN_i$ new identities on a distinct rail of other cells in the row. Different cells may use the same rail in series. Wire the events on a rail from left to right, inserting its original two open legs at its home cell as one event with independent ends. Before substitution the new identities merely continue each exterior bit to the home cell. Merge each row into a block.

For a set-aside descriptor, fix a column of the rows. Cut just before the old hardware of that cell, separating the negative reserve ends of its replacement from the rest of the replacement. Alternatively cut just after the old hardware, separating its positive reserve ends. On the other cells put the entire computation on its own side. In either cut there is one binary wire per rail **except** those with a new identity at the chosen column. On those rails the indicated flattening of the replacement suffices. This follows by factoring that flattening as a rank factorization and following every other rail across the cut once. In particular a home rail has one crossing, on the indicated side of its two independent ends. The same cut is used in each row. Over the $2q$ cuts, the sum of the upper bounds on log rank is at most
$$
        2qE-2rm N_i+\sum_{\rm cells}
                (\log r_-+\log r_+)
           \le 2qE-U_i/(2M)
$$
by AP-007.9b, where $r_\pm$ are the two end ranks there. A zero factor gives zero immediately. The best cut gives log rank at most $E-U_i/(4Mq)\le(1-\delta_0)E$ with fixed $\delta_0>0$.

For the other estimates we use the [numerical and size bookkeeping](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L4988-L5100) unchanged. Explicitly, before a layer the log path count with calls removed is at most $C_1W_i$, by summing the structural counts in AP-007.9b geometrically and including descriptors, switches and free incidences. Use $c>C_1+5000$ in that lemma. Truncate the entering exponents to $[-2048E-(C_1+2)W_i,2048E)$ before replacing. The positive tail and the new high error are divisible at level $2048E$. The negative tail and new low error each cost at most $2^{-2048E}$ by $U_i\ge W_i\ge e$. The updated exponents have magnitude $O_c(W_i)$. Thus all discarded contributions have the denominator bound in (1). The number of layers is $O(\log h)$ and the occupancy multiplier per layer is polynomial in $h$. Exact evaluation at the cutoff costs a polylogarithmic factor in $h$. With $W_i=O(Dh^{3\kappa})$ one gets an ordinary stage of size at most $Dh^{4\kappa}$.

Iterate a fixed number of times greater than $A/(a-4\kappa)$, stopping early at size $e h^{\epsilon/2}$. The occupancy log stays $O((\log h)^2)$, leaving ample copies for groups of $H$. The short descriptors and their circuits still have size $V^{o(1)}$. The final fixed permutation network of the cited iteration acts on **factor labels** in $O(e\log T)$ size and supplies the claimed replicated topology. Summing the set-aside ranks adds only $V^{o(1)}=o(E)$ to their logarithm. This proves (1) with a slightly smaller $\delta$.

## 3. Two elementary devices

**Forgetting the ordering.** Let $\mathcal G$ permute the $E/Q$ blocks of $Q$ successive rails, preserving their internal order and acting the same way on both ends. Let
$$
      \mathcal S(B)=\sum_{\pi\in\mathcal G} P_\pi B P_\pi^{-1},
           \qquad m_0=|\mathcal G| .
$$
Here $P_\pi$ permutes binary strings by their coordinates. Then
$$
   \log m_0\le (E/Q)\log E=o(E),\qquad \mathcal S(I)=m_0 I .
$$
If in a sum we reorder each term separately by an arbitrary member of $\mathcal G$, applying $\mathcal S$ to the answer gives exactly the same matrix. There is no division by $m_0$. The operation increases the log rank and the log absolute error bound by at most $o(E)$ and preserves integral divisibility.

**A fixed choice of wires.** Suppose $T$ workers have directed strings to exchange with at most $\lambda/(2T)$ incoming and at most that many outgoing bits per worker. Here $\lambda$ is any fixed small positive dyadic fraction of $e$, taken so that $\lambda/T^2$ is integral. Use two arrays of $\lambda$ binary wires, each giving $\lambda/T^2$ wires per ordered pair including equal pairs. For each pair $(i,j)$ concatenate its strings in a specified order and divide into $T$ consecutive chunks with lengths differing by at most one. Give the first chunks the extra bits. Send chunk $k$ first from $i$ to $k$, then from $k$ to $j$. For any ordered pair in either array the load is at most
$$
                      \lambda/(2T^2)+T\le\lambda/T^2
$$
for large $h$, since $T=V^{o(1)}$. Pack chunks by the remaining index in numerical order, forcing all unused bits to zero. This uses $O(T^3)$ chunk records and the original string descriptors. Splitting at both sorts of boundaries costs at most the sum of their counts. The middle worker merely compares two slices. For a shared summation variable choose either direction, so the two occurrences agree exactly and are counted once. This is a fixed tensor contraction, with no assumption that the computations run in time order across workers.

## 4. A fixed network with a data input

Choose as elementary factor a universal signed computation on $O(h)$-bit words, with a work limit $\lfloor V/h^{c_0}\rfloor$ for a sufficiently large absolute $c_0$. This choice precedes the acceleration. A trivalent implementation of size at most $V$ follows by guessing a trace, testing the consecutive configurations and sorting memory accesses by address and time. A bitonic sort takes $O(h^2)$ layers, and initialization, word operations and interpretation take a fixed polynomial in $h$ per step. Force canonical padding and return the product sign. Each accepting computation path has one extension. This also gives a trivalent verifier of size $Lh^{O(1)}$ for any bounded computation of length $L\le V^3$ used below, including its inputs and outputs. The exponents in these overheads are basic. See the [bounded computation verification](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2727-L2775).

Fix the routing constants and a structural lower bound for $\delta$ from the cut argument in (1), independent of $K,A$. Then choose $\lambda=\sigma e$ for a fixed sufficiently small negative power of two $\sigma$ so that
$$
                  4\lambda<\min(\delta E/4,E/100).
$$
There will be two separate uses of the wire device, one for data and one for the small control computation, hence four arrays in total. For a free string $Y$ of $B=e h^{-K/2}$ bits give each worker its own $B/T$ bits. These will eventually contain the program and instructions for that worker. The quantities $p,B/T,\lambda/T^2$ are multiples of $H$ for sufficiently large $h$, since they are powers of two of size $V^{1+o(1)}$. Reserve also a common setting $v$, supplied identically to every worker, from
$$
       \{*\}\ \cup\ \{k\in\mathbf Z:-30E\le k<20E\},
       \qquad  j(*)=0,\quad j(k)=k .
$$
Use fixed length canonical encodings, with $*$ distinct from the representation of the integer $0$. Each worker has its $2p$ rail bits, $8\lambda/T$ incident bits of the four arrays, its part of $Y$, and $O(h)$ common setting bits. They fit in $P$. The arrays use fixed port orders and the unused pins are zero. Place the rail fields, the header of $Y$ and the fixed-length encoding of the setting at known offsets. The interpreter can read the remaining lengths and offsets from the header. It need not know $\sigma$ when its hardware is built.

Let $Z(Y)$ be the sum of the $T$-factor products with weight $2^{j(v)}$ over $v$ and all assignments to the four arrays, each wire bit used at its two indicated pins. Define $\widehat Z(Y)$ the same way with $\widehat R$. By (1),
$$
       Z(Y)-\widehat Z(Y)=C_Y+G_Y+L_Y,\qquad
                  \operatorname{rk} C_Y\le 2^{(1-\delta/2)E}.       \tag{2}
$$
In fact we add at most $2^{4\lambda+O(h)}$ ranks. The exponent loses at most $30E$ bits in the high error and grows by at most $20E$ in the low error. Thus $G_Y,L_Y$ have level $900E$, and the denominator exponent of $C_Y$ is at most $e h^{O(1)}$.

To compress $\widehat Z$ put the four arrays **inside** the replicated graph as equality connections. For this, transpose the $H$ workers in each bundle against successive groups of $H$ pins at a time. This gives one bundle of consecutive pins belonging to one worker. To transpose, exchange the row and column address bits one pair at a time. When the bits differ the required partner is at the base address with that column bit flipped and the lane with that row bit flipped. Supply both inputs by fixed edges with XOR displacements, copying as needed, and select by the two address bits. This costs $O(\log H)$ per position and permits tables depending on lane. Now whole bundles of the two ends of each array connection match by fixed base relabeling, since $\lambda/T^2$ is divisible by $H$. Use the same transpose for $Y$ and the rails. Reserve the rail and $Y$ fields at fixed offsets before acceleration and align each of the two rail fields, $Y$, and each worker-pair slice to $H$ copies; put the control headers in separate padded fields. This lets the two independent ends with the same $Q$-interval number meet at the same four-leg table. Terminate the two open ends of each rail at a single four-leg table $\delta_{a,x}\delta_{b,y}$, where $a,b$ are the exterior bits and $x,y$ their independent continuations. The open intervals on a rail leg are now precisely blocks for $\mathcal G$ within individual workers, and the intervals on $Y$ consist of consecutive bits in one worker.

Take one graph block of size at most $S=H\lceil e h^{2\epsilon}/H\rceil$, with $s=S/H$ base vertices after padding. The size follows from §2 and $\log H=O_K(\log h)$. Leave $Y$, rails and control inputs exposed. Tie unused pins locally to zero. This uses at most $O(e)$ more vertices. The exterior settings are $(v,\theta)$ with exponent $j(v)+j(\theta)$, prescribing the common setting and accelerator controls. Their description and circuits have size $V^{o(1)}$. The exterior map for a setting selects one entry, with $Y$ still free. In particular no array of $\lambda$ free bits needs to be summed by an exterior map.

Apply input 2 with
$$
 N=\lceil\log(4096 C_S S/\lambda)\rceil,\qquad z=20E .
$$
Then $\lambda/8192<X_*\le\lambda/4096$, so $z=O_\sigma(X_*)$ and $N\le a\log h$ eventually. Keep just $-30E\le j'<20E$. Higher terms are divisible at level $20E$, and lower terms together have magnitude at most $2^{-30E+X_*+o(X_*)}$. This gives a sum
$$
                    F(Y)=\sum_\nu 2^{j'_\nu} F_\nu(Y)
$$
differing from $\widehat Z(Y)$ by the two errors at level $19E$. A public choice $\nu$ includes $(v,\theta)$ and all reports for the compression. Each $F_\nu$ is the signed task contraction with fixed control pins and with the rails and $Y$ as inputs. The valid choices and plans can be checked and generated **without reading $Y$**. Total internal message length per plan is below $\lambda/2048$ for large $h$. Both ends of every interval of $Q$ rails go together to one task.

## 5. Realizing the plans without routing the external rails

We will select one value $Y_0$ with
$$
      Z(Y_0)=I+\sum_\nu 2^{j'_\nu}P_{\pi_\nu}F_\nu(Y_0)P_{\pi_\nu}^{-1}
                           \qquad(\pi_\nu\in\mathcal G).             \tag{3}
$$
In particular this uses **one** choice of the same four wiring arrays for every summand. We give the construction to check uniformity and multiplicities.

### Allocation from a public choice

Given $\nu$, compute the plan. Include a record for each task with its work cap, number of rails, number of incident message bits, number of $Y$ bits requested, and length of local instructions. Count both ends of internal messages in the incident total. For instruction length include at least one unit per task, the header, and $O(h)$ bits per port and per interval, with enough slack for addresses, lengths and ordering. The $Y$ requests refer to input intervals, not their contents. The same applies to the rail assignments. All these counts are available to the planning computation. Specified control and setting bits of total size $V^{o(1)}$ can be included literally in instructions.

Balance these coordinates as in [the published allocation argument](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5415-L5431). For a small fixed rational $\rho>0$, sort the tasks into joint classes by zero or intervals of ratio $1+\rho$ in each coordinate. Use cyclic assignment in each class, with deterministic tie breaking. Each coordinate load per worker differs from its mean by at most $\rho$ times the mean plus $V^{.7}$. Indeed paired tasks in a class differ by at most $\rho$ times the smaller value, with at most one unmatched task per pair of workers in that class. There are $h^{O(1)}$ classes and each individual task has size below $V^{.5}$ by the basic bounds and $H=h^K$. Average the pairwise estimate. Rational interval comparisons fit basic work per record.

A worker can use exactly $p$ rail pairs. Match the assigned deficits and excesses of whole intervals in order. A task whose rails are thus put at another worker receives both ends of the interval by a message. The instructions refer to the original task's addresses even when its physical source worker changes. The extra incident length per worker is at most $2(\rho p+V^{.7})$. Allocate the actual $p/Q$ intervals at each worker in this order, preserving the order inside each. The combined assignment is a permutation $\pi_\nu$ of the blocks. **Do not move the exterior bits back.** Their new order is the one allowed in (3).

Supply $Y$ intervals from their given owners to the assigned tasks, preserving both the initial labels and bit order. Each worker supplies $B/T$ bits and receives at most $(1+\rho)B/T+V^{.7}$. Internal messages have mean incident length below $\lambda/(1024T)$. Since $B=o(\lambda)$ and $pT=E$, choose $\rho$ sufficiently small that all these messages, including transfers of moved rail pairs, have incident load below $\lambda/(2T)$ per worker. Use the first pair of arrays from §3 to implement them. Tasks at one worker may use local connections. Unknown shared bits are summed once by the first leg and copied at the middle worker. Bits representing actual inputs are checked against them at the sending worker.

### The short control circuit

We detail the size argument to avoid a dependence on the length of the data being specified. With $s=S/H$, all of the following bounds use basic exponents.

* The number of task and port records and the cost of generating them are at most $s h^{O(1)}+V^{o(1)}$. Processing the assignments adds scans and sorts on these records, $O(e/Q)$ interval records and $O(T^3)$ chunk records. The interval term is at most $s h^{O(1)}$ because $H/Q=U_0$. An interval or string can be described by a constant number of $O(h)$-bit numbers. Only lengths and offsets, and never individual data bits of the long strings, enter the plan.
* Output the instructions in $T$ padded lists of the same length. Each needs at most $(s/T)h^{O(1)}+V^{.8}$ bits. For the task records this follows from balancing instruction length. Each worker also has $O(P/Q)$ home intervals, and can send or receive at most that order of moved rail intervals, plus the $Y$ requests from its tasks. Splits where a stream crosses chunk boundaries add $O(T^2)$ records per worker, since after concatenation there are only $T$ chunks per ordered pair. An intermediate worker copies at most $T^2$ chunks. All these bounds fit the displayed length. Choose fixed padding using the bounds before running the tasks.
* A computation guesses $\nu$ once, tests it, checks $j'_\nu=k$ for the exterior setting $k$, and produces these padded lists. Use canonical encodings, including for unused fields. For example, sorting records and computing prefix lengths costs a basic factor per record. The circuitry for the original settings $\theta$ fits in $V^{o(1)}$ bits and operations. By §4 we get a fixed trivalent verifier with unique extension for each valid guess, of size
$$
                          L_0\le s h^{O(1)}+V^{.9}.
$$
  This includes the padding, initialization, fixed advice and all instruction outputs. Its inputs besides the guesses are just the bits of $k$. The old choice $v$ within $\nu$ is guessed independently of $k$. No test that $v=k$ is made.

For clarity, distribute this verifier directly. Put its gates cyclically at the workers, leaving each output list at its specified recipient by a final connection. Each worker handles $O(L_0/T+1)$ gates and a list of the preceding size. Local summation indices are guessed exactly once. For a verifier wire joining different workers the shared bit of the array supplies the summation index, so neither local evaluation adds an independent copy. Direct each internal bit toward one of its two incidences and handle output bits in the same way. All these endpoints are now fixed, independent of the guess. Supply the bits of $k$ from the common setting locally, using bounded fanout gates if necessary. The incident length is $o(\lambda/T)$ by taking $K$ large. Use the second pair of arrays from §3 for these connections. The plan for these arrays is **fixed**. Its instructions, including addresses for single control bits and intermediate chunks, require a basic factor per incident bit or chunk. As a result each worker can be specified by
$$
                          (s/T)h^{O(1)}+V^{.95}
$$
bits. This includes the local verifier description with its fixed constants, the local wire schedule for that verifier, a program interpreting the variable lists of task instructions, and a copy of the $V^{o(1)}$ common dictionary. The verifier itself never generates these fixed descriptions. In particular there is no control output per bit of $Y$. There is an instruction per interval, and later the workers transfer the bits on the data arrays.

### Closing the input and checking the sum

Take $K$ even sufficiently large that the last bound is $o(B/T)$, using $s/T=O(P h^{-K+2\epsilon})$. The powers in the bounds were basic. The work per worker including interpretation, all input reads, communication and task execution is at most $(S/T)h^{O(1)}+V^{.98}$ by the balanced work caps and the array sizes. Take $A$ sufficiently large that this is $o(V/h^{c_0})$. The choices are consistent since $S/T=O(P h^{2\epsilon})$, and the exponents and the bound on $K$ do not require a prior choice of $A$. All assertions are for sufficiently large $h$ with these parameters fixed.

Write the resulting descriptions at the data pins, padding to obtain $Y_0$. Each worker has read access to its entire portion of $Y_0$, including program bits, for the interval transfers. This does not require putting the values of those bits into the verifier. Its graph and its output formats were computed with the pins of $Y$ free. Descriptions can therefore be fixed after constructing the verifier, even though the task network eventually receives those same descriptions as data.

For setting $*$ all workers enforce equality on their own rails and zero on all four arrays, with one accepting path on equality. For setting $k$ they enforce their parts of the verifier with its second pair of arrays. With the resulting instruction lists they execute the tasks, enforce the first pair of arrays and give the product sign. Each successful verifier guess has a unique trace extension. For that guess each assignment of task messages and accepting local paths has one realization on the fixed wires. The checks at senders, the two consecutive portions of each route and the zero padding rule force all other bits. Conversely an accepted assignment gives these very choices. Summing over the common setting counts every public choice only at its own $k=j'_\nu$. Distinct public choices giving the same instructions are still counted separately. This proves (3).

## 6. The determinant

Apply $\mathcal S$ to (3). The orderings disappear, giving the **exact** identity
$$
                        \mathcal S Z(Y_0)=m_0 I+\mathcal S F(Y_0).
$$
Subtracting and using (2) and the errors of §4 gives
$$
                 m_0 I=C'+G'+L',\qquad
                   \operatorname{rk} C'\le 2^{(1-\delta/3)E},
$$
where $G',L'$ have level $18E$ for large $h$. A common denominator of $C'$ is $2^b$ with $b\le e h^{O(1)}$.

Write $n=2^E$, $r=\operatorname{rk} C'$. The following matrix is integral by the equality itself; there is no separate rounding of the low error. The matrix
$$
                      2^b(m_0 I-L')=2^b(C'+G')
$$
has nonzero determinant, since $\|L'\|_{\rm op}\le n2^{-18E}<1$. Its log absolute determinant is at most
$$
                      n\big(b+\log(m_0+n2^{-18E})\big)=n(b+o(E)).
$$
Expansion by columns on the right gives divisibility by $2^{(b+18E)(n-r)}$. Consequently
$$
                  \frac r n\ \ge\ \frac{18E-o(E)}{b+18E}.
$$
This contradicts $r/n\le2^{-\delta E/3}$. Even $\log(1+b/E)=o(E)$ would suffice. This contradiction proves the theorem over $\mathbf Q$.

A modular plane is monotone for the more restrictive blocked comparisons. To pass to a prescribed number field one can use the [extension of rational points to the blocked spectrum](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L685-L749), taking compatible extensions by compactness, then homogenize and minimize as in [AP-007.8c §§1–2](a-three-site-height-obstruction-over-the-base-field.md#1-statement). Alternatively start over $\mathbf Q$ and take the extension of the joint laws in [AP-007.8d](construction-of-the-joint-prime-prices.md). None of these steps feeds a price assumption back into the contradiction.

**Scope and attribution.** This is a paper proof. The replicated computation, use of a universal factor, acceleration followed by one more compression, and diagonal strategy come from [OpenAI's proof](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L5102-L5532). The explicit substitutions in AP-007.9a–b, the rank cuts in §2, the sum over block orderings and implementation on fixed arrays in §§3–6 give an alternative in dimension one. We still use the published reduction of the internal load of replicated networks and its exact implementation with tagged calls. No claim is made here of eliminating that input or of obtaining all higher-dimensional flats.


**Audit and replay.** Two independent reviews checked the row cuts, compression hypotheses, fixed two-stage arrays, symbolic instructions and closed input, conjugation on both rail ends, and integer determinant. The [exact finite controls](check-plane-rail-cuts.js) include 144 signed rows with reused rails, 1,728 local/spliced and 432 synchronized two-row rank comparisons, 12 determinant instances and 108 worst precision windows. Separate controls checked 480 routes on the fixed arrays, equality-preserving transpose, and the loss of precision that would occur if the symmetrization were divided by its group order. These checks are not a substitute for the proof or the explicitly retained compression results.
