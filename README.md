# The room that lost a dimension

**Yuqi Meng · v1.0.0 · [MathDB #316224](https://mathdb.com/p/k2656ea14b0f/poincare-conjecture) · JSP-000007 · Exposition**

A flat room wraps vertically every metre. Only 11/16 of the usual volume lies within a metre of the observer. Slice the ball, explain the missing caps, then follow why noncollapse matters to the Poincaré proof.

[Read the illustrated essay](Essay.pdf) · [Watch the film](https://raw.githubusercontent.com/YuqiM/Poincare-Volume/v1.0.0/Film.mp4) · [Download the offline lab](https://raw.githubusercontent.com/YuqiM/Poincare-Volume/v1.0.0/Lab.html)

For a circle of circumference L and radius of observation r, put u = min(1,L/(2r)). The retained fraction is (3u − u³)/2. The lab varies the initial metric. Each flat room is individually stationary under Ricci flow. The essay explains the smooth no-local-collapsing theorem, the additional work needed for surgery, extinction and the connected sum argument.

[Volume.lean](Volume.lean) verifies algebraic consequences of the slice formula. **The geometric derivation and the Poincaré theorem are outside its scope.** The proof is due to Grigori Perelman, building on Richard Hamilton. See Perelman on [entropy](https://arxiv.org/abs/math/0211159), [surgery](https://arxiv.org/abs/math/0303109) and [extinction](https://arxiv.org/abs/math/0307245). MathDB credits the separate formalization to Ziyang Qin, Yuan Liao, Ayush Khaitan and Bennett Chow.

## Check the release

Save Lab.html locally and open it in a browser. The lab needs no server. Captions are embedded visually and also available in [WebVTT](Film.en.vtt) and [plain text](narration.txt).

With Git, elan, Bash, Python 3, Node.js 20+ and GNU coreutils, run the following in the release directory. Lean 4.34.1 and the Mathlib revision are pinned. First use needs network access and disk space for Mathlib.

```bash
sha256sum -c SHA256SUMS
lake exe cache get $(awk '/^import Mathlib[.]/{print $2}' *.lean | sort -u)
bash verify.sh
```

The script builds the Lean files, rejects warnings in the local proofs, compares every theorem’s printed axiom dependencies with [axioms.txt](axioms.txt), checks the allowed set and runs the lab tests. No external proof repository is needed.

## Sources and disclosure

Yuqi Meng initiated the project and directed publication. ChatGPT generated the exposition, mathematical exercises, code, illustrations, tests and synthetic narration. The checks are internal. No independent review, committee selection or award is claimed.

The code is distributed under [Apache 2.0](LICENSE). Original explanatory text, illustrations and film are offered under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) to the extent rights apply. Third-party works retain their own terms.

For optional media rebuilds, work in a copy. Use Python 3 with ReportLab for make_essay.py and Pillow plus FFmpeg for make_film.py. See the scripts for Fraunces, Inter, DM Sans and DejaVu Sans paths. Running the film script replaces Film.mp4 with a silent captioned edition unless passed a file listing three 56-second narration WAVs, one per line. Stems are excluded. Checksums identify the released media.
