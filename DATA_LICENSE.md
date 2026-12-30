# EvidenceValue data and third-party attribution

Code in this strategy is distributed under the repository's Apache-2.0 license.
The Mostly Basic Python Problems (MBPP) dataset and derived program examples,
tests, hypotheses and execution panels retain their upstream data terms.

- Google Research authors, *Program Synthesis with Large Language Models*
  (Austin et al., 2021), https://arxiv.org/abs/2108.07732.
- Source: https://github.com/google-research/google-research/tree/master/mbpp
  ; upstream dataset declaration: https://github.com/google-research/google-research#readme.
- Data license: Creative Commons Attribution 4.0 International,
  https://creativecommons.org/licenses/by/4.0/ .
- Changes: a 420-record source subset was retained; function syntax was
  normalized, controlled program mutations and additional input expressions
  generated, actual execution observations collected, paired finite-world
  scenes and exact decision-value targets constructed. This derivative
  study is not the original MBPP benchmark or a Google-endorsed dataset.
- The original dataset README is preserved in the src/evidence_value directory.

The model checkpoints are not distributed with this archive; users obtain
them under their respective terms. Model identities and digests do not
grant additional rights over upstream weights.
