Cover symmetries and an alternative to Schubr's bijection for Clarke, Davis and Higashitani's preorder polytope question
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.
Build with Tectonic 0.17.0 using tectonic note.tex or run pdflatex note.tex twice.
All references and mathematical text are in note.tex.
Theorem 1 has a written proof and linked Lean inverse identities.
The coordinate test and Corollaries 4 to 6 have written proofs.
Run python3 check.py with Python 3.9 or newer and assertions enabled.
The program enumerates principal ideal additions and rank relabellings
through n = 5. It checks the joint coefficient recurrence, both marginal
distributions and the three sums. Predecessor sets use masks 1, 2 and 3.
Columns give n, labelled diagrams, vertices, then coefficients in ascending
powers of z (mixed steps) and y (base-two logarithm of group order).
0 1 1 [1] [0, 1]
1 9 4 [3, 1] [1, 2, 1]
2 81 18 [11, 6, 1] [5, 8, 4, 1]
3 729 84 [43, 31, 9, 1] [22, 36, 19, 6, 1]
4 6561 396 [171, 152, 60, 12, 1] [95, 163, 95, 34, 8, 1]
5 59049 1872 [683, 721, 354, 98, 15, 1] [409, 736, 473, 190, 53, 10, 1]
