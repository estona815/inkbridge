# InkBridge

[Open the live comparison](https://estona815.github.io/inkbridge/compare.html) · [Original two-site release](https://github.com/estona815/inkbridge/tree/42b042a93cdeaee1a8c410c9ae6c2fd310100d34)

## Start here · Equal-area challenge

Extract the folder and open **compare.html** in a modern browser. No build step, network, account or key is required. Choose **Restore both**, then **Remove cells 29 + 41**. Both designs print 37 cells. Only B still connects the contacts. Try any pair or inspect all eight minimum plans. **Edit a film** opens the general single-loss solver. The pair study uses only the supplied worn strip.

![Two designs subjected to the same pair of lost sites](equal-area.png)

Plan A is the original minimum-cost output. Plan B chooses among the eight minimum layouts by fewest disconnections under 66 horizontal and 60 vertical site pairs, breaking ties by row-major cell numbers. All sites count, even blank ones. A fails on four vertical pairs and B on zero. Restricting the denominator to two printed sites gives 4/38 and 0/36 respectively. Two layouts tie for best. We selected and evaluated B on the same synthetic fixture. A longer scratch can still disconnect both designs.

### One more site changes the result

Click **Extend to 29 + 41 + 53**. Both plans disconnect. The live comparison keeps the original layouts fixed and enumerates all 108 straight three-site scratches on the same synthetic grid. A fails 13 times and B fails 7 times. The original pair counts remain 4 and 0 of 126. Use `python3 scratch.py` to reproduce the three-site counts. The pinned submission ZIP and screenshot predate this extension. The two scratch sets have different denominators. These examples test connectivity only.

Run `python3 pairs.py` for the independent exhaustive comparison. It imports sample.py and reads the original strip from index.html. Run `node check.cjs` for small-grid checks. Expect a few seconds on a laptop. Tested with Python 3.9.6 and Node 24.22.3. The browser and Python versions enumerate the same designs using different connectivity implementations.

The established [disjoint paths problem](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.connectivity.disjoint_paths.node_disjoint_paths.html) is the starting point. The contribution here is an editable minimum-addition problem with a side-by-side failure demonstration. No NetworkX code is used. [Research on printed silver traces](https://www.sciencedirect.com/science/article/pii/S2214180422000666) measures physical changes in resistance. This app tests graph connectivity only. The examples and code were made for this event using OpenAI Codex under participant direction. No third-party assets or datasets are bundled. No separate open-source license is granted.

Open index.html next to flow.js. The browser runs locally with no install, telemetry or server. Use the four examples or select cells to change the film.

![Initial critical cells](before.png)

## Choose the scratch length before printing

Try **Extend to 29 + 41 + 53** and scroll to C. A and B fail this test. C adds sites 60, 64, 65 and 66 to the initial 34. All 108 straight triples pass. Adding one more cell to A or B cannot produce C. The order of design decisions matters here.

Run `python3 area.py` with Python 3.9+ and assertions enabled. The search starts from the original strip, then separately from A and B with their added sites locked. For each disconnected scratch, any repair must print at least one site on the boundary reachable from the left contact. The solver branches on all such sites for one failed scratch at a time, increasing the allowed area until it finds a solution. A separate exhaustive check rejects every smaller budget by direct flood fill.

| Starting strip | Further sites in one minimum repair | Total printed | Smaller layouts rejected |
|---|---|---:|---:|
| Original | 60, 64, 65, 66 | 38 | 7,176 |
| A | 60, 64, 65, 66 | 41 | 5,489 |
| B | 18, 19, 60, 64 | 41 | 5,489 |

Each short straight scratch fits inside a triple. Passing every triple thus covers shorter straight marks by monotonicity. The same 108 marks were used for design and evaluation. No material savings, defect frequencies or performance on other strips can be inferred. The pinned two-site Devpost archive remains unchanged.

## One connection can hide sixteen weak spots

The worn strip connects both contacts, but losing any one of 16 critical cells disconnects it. Select **Show reinforcement**. Three additions preserve a crossing through all 37 single removals. The trial removes one cell and restores it before testing the next.

![Minimum addition](reinforced.png)

Switch to **Narrow passage**. One usable cell in a column must carry every path, so printing more anywhere else cannot fix the bottleneck. Make one blocked cell in that column available and try again.

![Impossible bottleneck](blocked.png)

## Method

Equal-area printed cells conduct through shared sides. Ideal side contacts can never fail. Split each usable cell into an input and output with a capacity-one edge. Existing cells cost zero, printable cells cost one and unusable cells are omitted. Add directed links both ways for adjacent cells and attach the contacts. Send two units by successive shortest augmenting paths using Bellman–Ford on the residual network. Reverse arcs allow a previous choice to be undone.

Two cell-disjoint crossings suffice because losing one cell can touch only one crossing. They are necessary by the vertex form of Menger's theorem with the two ideal contacts as terminals. An integral two-unit flow pays once for each new cell it uses. Nonnegative-cost cycles can be discarded, so a minimum-cost flow yields the minimum added area in this model. A separate flood fill tests every single removal on the result.

## Reproduce

Run these from the extracted folder with Node.js 18+ and Python 3. No third-party packages are required.

    node check.cjs
    python3 sample.py

The bit-mask oracle searches all optional fills of each of 19,683 three-state 3×3 grids. It found 4,672 feasible and 15,011 infeasible cases. Every solver minimum and infeasibility decision matched. The independent Python search on the displayed 12×6 example found no solution among 631 layouts with zero to two additions. Eight of 6,545 three-cell choices work. The app presents one optimum.

## Limits and disclosure

This is a synthetic design exercise for comparing print layouts before fabrication. Connectivity alone cannot predict resistance, durability or ink consumption. A scratch spanning both paths can break them together. Future work would compare measured resistance on test coupons before and after controlled defects. No fabricated samples or measured material savings are claimed.

OpenAI Codex generated the design, implementation, examples, tests, screenshots and written materials under participant direction. No external data, external images or AI services are used at runtime.
