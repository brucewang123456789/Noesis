# Weight Provenance Report

## 1. Scope and verification status

This report covers the complete successful confirmatory study, its original NPU preflight, and the six CPU reference policies. It is not a claim that every preliminary or failed experiment belongs to the final study.
The reference source archive and the original results archive were independently read and matched by SHA-256. The current storage scan verifies actual bytes against historical digests; a recorded digest alone does not establish present availability. No training or evaluation is repeated by this script.

- Formal study: FORMAL_COMPLETE; confirmatory success: True; six completed model-seed groups, 18 evaluation arms, 12 LoRA trainings, 648 optimizer updates, and 2,592 live audit trajectories.
- Formal LoRA: 12/12 historical digests matched to actual weight bytes in this scan.
- NPU preflight: 2/2 historical digests matched; both are byte-identical to the corresponding formal Qwen seed-17 adapters.
- CPU reference: all six historical source-archive weights were verified when this report specification was prepared; 6/6 found again in this storage scan.
- Total: 20 experiment roles, 18 distinct weight digests; 18 distinct digests found in current storage. Scan errors: 0.

## 2. Exact study binding

| Record | SHA-256 |
|---|---|
| Original source ZIP | `ac7840e6409e12213b6a9be3556e20676ed21ec40ba61f190442fc35a1b3c035` |
| Original formal results ZIP | `3c77279ddb94037bd82148ed94622b0cdf5a4a93b3f1d593ee9ef74324788e04` |
| Source manifest (153 files) | `fad994de2160a1924ba9961f65055b6c8a15ee673b1f0198b17e2120b96923eb` |
| Formal protocol | `cbb5bc78a3dcd38f8b4af8e4bbf33283459df7fe62267061852003e0370a63b0` |
| Frozen formal supervision | `7ff9e0803898ad19c66262eeac845d70f922a809b7dd4c7c7afeb0d64c4e4ab5` |

The formal results contain the identical source manifest and bind it to the exact protocol, supervision data and backbone revisions. The 169 archived result entries were independently checked against their hashes; all six completion manifests were reconciled with the archive and the recorded excluded-weight hashes. The 12 LoRA binary digests agree across the original exclusion manifest, training status and individual completion manifests.

## 3. Weight-to-experiment mapping

| Phase | Model | Seed | Training arm | Weight SHA-256 | Current storage |
|---|---|---:|---|---|---|
| Formal | olmo-hybrid-7b | 17 | imitation | `f87ad83a252e61e60bbef5f43ef1a51dca08b6882bc0dc8119b8f9ebced3e1a9` | Exact SHA-256 match |
| Formal | olmo-hybrid-7b | 17 | regret | `5f57ba30e40e6a938838a641ac5ac122dfd815617faf6b573255a8bece39d6d3` | Exact SHA-256 match |
| Formal | olmo-hybrid-7b | 29 | imitation | `5047ea5820147e7d3579b15027e0b2f939c0349da7382e63893518e7a3bd21f6` | Exact SHA-256 match |
| Formal | olmo-hybrid-7b | 29 | regret | `c7fb25a8865a9cb2688356c6999ef375b076d49312738fe48f512fe51a6cea8c` | Exact SHA-256 match |
| Formal | olmo-hybrid-7b | 43 | imitation | `3391ae3af2e197446562d1cfe063b484f12e82933f9598cc5219eb7672933a6f` | Exact SHA-256 match |
| Formal | olmo-hybrid-7b | 43 | regret | `cdea56ba80b71d8f75f401fb185961e06c40e797d7d05df40636d23ec30cd568` | Exact SHA-256 match |
| Formal | qwen25-coder-7b | 17 | imitation | `ed39ea1fb48d8fd1925b2a184e2129d73aab41f57fae500ec89063a35573b0d8` | Exact SHA-256 match |
| Formal | qwen25-coder-7b | 17 | regret | `3ef63e84c28dc4748bee198b4920a20dba3fa4d9991d1983de16cb8eb6998b4d` | Exact SHA-256 match |
| Formal | qwen25-coder-7b | 29 | imitation | `7c8d1b817efc7b5dd7726bf9b82bfc00389f5366af8261c8ab047384683ce7af` | Exact SHA-256 match |
| Formal | qwen25-coder-7b | 29 | regret | `c641cedeea9ea17af8919c78b01aab46e0a315e622dd1590016cb95cc6fa27d1` | Exact SHA-256 match |
| Formal | qwen25-coder-7b | 43 | imitation | `b12885892dcb31a34d5815bc0e07b13a74d3a76e0c0b70d3f2ee437cc2fa7877` | Exact SHA-256 match |
| Formal | qwen25-coder-7b | 43 | regret | `e43577e409fdb3486de5de627b6ee34b2c630f032bc2a7460b5a89b6c2d2d62f` | Exact SHA-256 match |
| NPU preflight | qwen25-coder-7b | 17 | imitation | `ed39ea1fb48d8fd1925b2a184e2129d73aab41f57fae500ec89063a35573b0d8` | Exact SHA-256 match |
| NPU preflight | qwen25-coder-7b | 17 | regret | `3ef63e84c28dc4748bee198b4920a20dba3fa4d9991d1983de16cb8eb6998b4d` | Exact SHA-256 match |
| CPU reference | NumPy policy | 17 | imitation | `b79be53e8b6c8dc92caab97460d57550de5ece2bd8b99ba1a228cdc603aa10e6` | Exact SHA-256 match |
| CPU reference | NumPy policy | 17 | regret | `627f7bd50ecf44f60b6db434fcd0d7ed3e9813157aa40bbba1598017781f0991` | Exact SHA-256 match |
| CPU reference | NumPy policy | 29 | imitation | `8aed71d6752f8cf1dbc4dde5f1f88e60d4b3d365879a5ba7d1eba9ef50149b9f` | Exact SHA-256 match |
| CPU reference | NumPy policy | 29 | regret | `badda81f0df004f4a8047d3a79b0241f8bfaee99390d5605cd1d90bbaeb7622e` | Exact SHA-256 match |
| CPU reference | NumPy policy | 43 | imitation | `1ba5d036e1eda9ce923220810e36cda98d26998919bd429c872551d42cef10ff` | Exact SHA-256 match |
| CPU reference | NumPy policy | 43 | regret | `36be6abfce7430b657a7c966809cff6c23103b633faf3930760b6af1c2e41b64` | Exact SHA-256 match |

## 4. Formal study metrics

The table preserves the original formal summary values, averaged over all planned seeds. The evaluation unit is the independent source pair (64 pairs). These are not external benchmark pass rates.

| Model | Arm | Expected net utility | Greedy net utility | Mean regret | Expected wrong |
|---|---|---:|---:|---:|---:|
| olmo-hybrid-7b | base | 0.106417350610 | 0.168690972222 | 0.111104350779 | 0.000000000000 |
| olmo-hybrid-7b | imitation | 0.113694177766 | 0.171532118056 | 0.103827523623 | 0.000000000000 |
| olmo-hybrid-7b | regret | 0.158151705930 | 0.171730902778 | 0.059369995459 | 0.000000000000 |
| pooled | base | 0.106931998707 | 0.149893229167 | 0.110589702682 | 0.000000000000 |
| pooled | imitation | 0.111339346110 | 0.156304687500 | 0.106182355279 | 0.000000000000 |
| pooled | regret | 0.146776575432 | 0.168794270833 | 0.070745125956 | 0.000000000000 |
| qwen25-coder-7b | base | 0.107446646804 | 0.131095486111 | 0.110075054584 | 0.000000000000 |
| qwen25-coder-7b | imitation | 0.108984514454 | 0.141077256944 | 0.108537186935 | 0.000000000000 |
| qwen25-coder-7b | regret | 0.135401444935 | 0.165857638889 | 0.082120256454 | 0.000000000000 |

## 5. Per-role evidence linkage

Each logical archive path below identifies the original record; no machine-local absolute path, account name or access credential is included. Training-state digests are distinct from serialized adapter-file digests.

### 01. Formal / olmo-hybrid-7b / seed 17 / imitation

- Weight record: `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/imitation/adapter/adapter_model.safetensors`
- Serialized SHA-256: `f87ad83a252e61e60bbef5f43ef1a51dca08b6882bc0dc8119b8f9ebced3e1a9`
- Optimizer updates: 54
- Initial trainable-state digest: `8c9a1619737a6dbf7615b0c8a015c49fc72e982b2dd7e2d1598eda6bcfeda33f`
- Final trainable-state digest: `51614923668638526e938586ab7d2a48538ee476c1c3f7dcd52f27a5fef053d3`
- Input digest: `079379c5ddf14bd56361ce64fcf8fd0dd30b59cfb0be953a2cfd73433d09d986`
- Expected utility: 0.111173978511; wrong: 0.000000000000.
- Greedy utility: 0.168985243056; wrong: 0.000000000000.

| Original evidence record | SHA-256 |
|---|---|
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/DONE.json` | `af87f57973c5b383e43b8a744a1d9c644281a17d3a07f95770ac96fb20f9b7dd` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/identity.json` | `6305abe9f9202c9df674ccfa2301fb182694d3e55189a38f93133e463de82c35` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/imitation/adapter/adapter_config.json` | `b575b252845f6b9711262888c5adc3a17fff1c93e7b2662db0543512484b54e5` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/imitation/live_audit_rows.json` | `ac46cb7a0b32444dab6c3d6bccf74e52f97d0e7fd4229c1d45f8f08b4b5bfcbf` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/imitation/live_audit_summary.json` | `cab4b16ae4b899412aa45558bef3f16539d22b00ed54efaa27f07b5ff2c7ab9e` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/imitation/loss.jsonl` | `27d45104ebe8ad14633187c1f9b44c6535b495325db96f99712e495d41e26e81` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/imitation/rows.json` | `6bc09f5b2ad36771e786d0ca8b9bf8302cd0e57a4142e720d6dc3fe062e9167d` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/imitation/train_status.json` | `f206bee480a75865dfcfcdb9ff9a108f1abb2c9ccae8ef062877fa8aeac4dfb8` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/status.json` | `8cec873d435c17067d1916ed2c311f714e316943b2b8230d504b1327352e9419` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/token_manifest.json` | `079379c5ddf14bd56361ce64fcf8fd0dd30b59cfb0be953a2cfd73433d09d986` |

### 02. Formal / olmo-hybrid-7b / seed 17 / regret

- Weight record: `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/regret/adapter/adapter_model.safetensors`
- Serialized SHA-256: `5f57ba30e40e6a938838a641ac5ac122dfd815617faf6b573255a8bece39d6d3`
- Optimizer updates: 54
- Initial trainable-state digest: `8c9a1619737a6dbf7615b0c8a015c49fc72e982b2dd7e2d1598eda6bcfeda33f`
- Final trainable-state digest: `a4ae5c6bd89d89f6de08bbb0840c0b16cc0b1c4862fa5260dc453f1f31b2a275`
- Input digest: `079379c5ddf14bd56361ce64fcf8fd0dd30b59cfb0be953a2cfd73433d09d986`
- Expected utility: 0.164631587486; wrong: 0.000000000000.
- Greedy utility: 0.168313368056; wrong: 0.000000000000.

| Original evidence record | SHA-256 |
|---|---|
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/DONE.json` | `af87f57973c5b383e43b8a744a1d9c644281a17d3a07f95770ac96fb20f9b7dd` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/identity.json` | `6305abe9f9202c9df674ccfa2301fb182694d3e55189a38f93133e463de82c35` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/regret/adapter/adapter_config.json` | `b575b252845f6b9711262888c5adc3a17fff1c93e7b2662db0543512484b54e5` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/regret/live_audit_rows.json` | `8203356518c1ffa6bb6d2b87f273ed89166498052fedcd890bdd01f0a97de8ea` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/regret/live_audit_summary.json` | `6dcffe25b27b2fd11ec25b35da45d39583bbdff9d53f395e01d19fe37a46d341` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/regret/loss.jsonl` | `f6747a6ee43fba2fa299943afc6a3656306715b1a5a92b0cd00a785d221db323` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/regret/rows.json` | `ce73972b23ffea1c4475a74e656b0d78d9ed90aaec8e13d15e302204790dad4f` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/regret/train_status.json` | `12044ff2938759d23a4c8d34f357bb2c9f700549fe3698c23a0f5bab5fbfa99e` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/status.json` | `8cec873d435c17067d1916ed2c311f714e316943b2b8230d504b1327352e9419` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/token_manifest.json` | `079379c5ddf14bd56361ce64fcf8fd0dd30b59cfb0be953a2cfd73433d09d986` |

### 03. Formal / olmo-hybrid-7b / seed 29 / imitation

- Weight record: `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/imitation/adapter/adapter_model.safetensors`
- Serialized SHA-256: `5047ea5820147e7d3579b15027e0b2f939c0349da7382e63893518e7a3bd21f6`
- Optimizer updates: 54
- Initial trainable-state digest: `d440322f4fe5072312b9bf7d3a721ee067fc0ac607e1f9e933d86f5d9c65c81f`
- Final trainable-state digest: `a422aa282636b1941582084f9ca8088d7d981363b89ce055ada0c762163c2787`
- Input digest: `079379c5ddf14bd56361ce64fcf8fd0dd30b59cfb0be953a2cfd73433d09d986`
- Expected utility: 0.114567378697; wrong: 0.000000000000.
- Greedy utility: 0.170998263889; wrong: 0.000000000000.

| Original evidence record | SHA-256 |
|---|---|
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/DONE.json` | `96be4d25bfe8293bf010c6425572c10536ab6709d13a0f50df78e157b8bc8194` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/identity.json` | `6305abe9f9202c9df674ccfa2301fb182694d3e55189a38f93133e463de82c35` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/imitation/adapter/adapter_config.json` | `0851fffde9c8c664c30cf7ed3e2b1beda5162f2dae55d951b039674eedef29c3` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/imitation/live_audit_rows.json` | `3de4c7809e15e7284d7c9d4e26138a4ce9d26576b1098c53e1f8cd493b0e21fb` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/imitation/live_audit_summary.json` | `d8b634e1aadf3e23889e4acaccbecf8d64a8593903f2da4d04f864f34e1f6f57` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/imitation/loss.jsonl` | `4d23386d31eb370a25d5f3c30327f07aa6bc27a41a6e900916701a3de7de82aa` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/imitation/rows.json` | `e41e0ebf94e1a2a429586a4287b3d93ac131dc456377ea0fb6302cc817a355d9` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/imitation/train_status.json` | `919ebfe84884a77a9375fb1edb52db23eb23cf359d41d8cfa3b181491d197f57` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/status.json` | `3931ea9db965fb097fa1a7591d1f72b4e9ddc8731ea08466f37db53edbbcd4bb` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/token_manifest.json` | `079379c5ddf14bd56361ce64fcf8fd0dd30b59cfb0be953a2cfd73433d09d986` |

### 04. Formal / olmo-hybrid-7b / seed 29 / regret

- Weight record: `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/regret/adapter/adapter_model.safetensors`
- Serialized SHA-256: `c7fb25a8865a9cb2688356c6999ef375b076d49312738fe48f512fe51a6cea8c`
- Optimizer updates: 54
- Initial trainable-state digest: `d440322f4fe5072312b9bf7d3a721ee067fc0ac607e1f9e933d86f5d9c65c81f`
- Final trainable-state digest: `2438574daa464212ab86720aaf0c4f78647544f224ac3dd8973e2dc94b5eeb2b`
- Input digest: `079379c5ddf14bd56361ce64fcf8fd0dd30b59cfb0be953a2cfd73433d09d986`
- Expected utility: 0.154336063145; wrong: 0.000000000000.
- Greedy utility: 0.174503472222; wrong: 0.000000000000.

| Original evidence record | SHA-256 |
|---|---|
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/DONE.json` | `96be4d25bfe8293bf010c6425572c10536ab6709d13a0f50df78e157b8bc8194` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/identity.json` | `6305abe9f9202c9df674ccfa2301fb182694d3e55189a38f93133e463de82c35` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/regret/adapter/adapter_config.json` | `0851fffde9c8c664c30cf7ed3e2b1beda5162f2dae55d951b039674eedef29c3` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/regret/live_audit_rows.json` | `8203356518c1ffa6bb6d2b87f273ed89166498052fedcd890bdd01f0a97de8ea` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/regret/live_audit_summary.json` | `6dcffe25b27b2fd11ec25b35da45d39583bbdff9d53f395e01d19fe37a46d341` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/regret/loss.jsonl` | `c57e1835f8713e9112b48f6c8ea98188d76b4d05fe573a769c5a27aa046d30d9` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/regret/rows.json` | `ba70022ca86ff9d5d10094310de8ca907051ff794f589116b98ed8f333f7ef4f` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/regret/train_status.json` | `13325cf793a071ff2a6dd6baed1790fc226700643badbc4c5a104769faefc483` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/status.json` | `3931ea9db965fb097fa1a7591d1f72b4e9ddc8731ea08466f37db53edbbcd4bb` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/token_manifest.json` | `079379c5ddf14bd56361ce64fcf8fd0dd30b59cfb0be953a2cfd73433d09d986` |

### 05. Formal / olmo-hybrid-7b / seed 43 / imitation

- Weight record: `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/imitation/adapter/adapter_model.safetensors`
- Serialized SHA-256: `3391ae3af2e197446562d1cfe063b484f12e82933f9598cc5219eb7672933a6f`
- Optimizer updates: 54
- Initial trainable-state digest: `1c56f79fad6aeff962fe42757ae843aaf3afd813a24bbef8771a44e67a74a055`
- Final trainable-state digest: `9a9a3051e4f4b1b8e9044306aeb77fd8e86c7b6b17a99fb51dc5f74f0f25b8b8`
- Input digest: `079379c5ddf14bd56361ce64fcf8fd0dd30b59cfb0be953a2cfd73433d09d986`
- Expected utility: 0.115341176088; wrong: 0.000000000000.
- Greedy utility: 0.174612847222; wrong: 0.000000000000.

| Original evidence record | SHA-256 |
|---|---|
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/DONE.json` | `f1aa5dc28ca376428571f70b5dfa60f1b9f60ef81eceb75cef0e22da58f9dc35` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/identity.json` | `6305abe9f9202c9df674ccfa2301fb182694d3e55189a38f93133e463de82c35` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/imitation/adapter/adapter_config.json` | `b575b252845f6b9711262888c5adc3a17fff1c93e7b2662db0543512484b54e5` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/imitation/live_audit_rows.json` | `b5cae9112748cc8748942400a9d98ccbc1bee56f1787cf577bb6d612d8b856e3` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/imitation/live_audit_summary.json` | `969cc24e5e5217e80c05ef5e60de945b328b173f3e6230d1318dc88a0d9d560f` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/imitation/loss.jsonl` | `30cfe02412f8380ab11255bd3bdca5fbef50fe33230271d486cfb1658e61eecb` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/imitation/rows.json` | `c0eb9a0c121e93f801a1537def201c1cc1a36219d68dbafe45ce1d587192b64f` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/imitation/train_status.json` | `55e8059f7f0eeaeb178459e878df265c9e09e0005286e37d69b279c45b2f45c3` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/status.json` | `5b08dc1db65821b17827979ba63b0cd9957af68ad7d50768a9e9e9da896525c6` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/token_manifest.json` | `079379c5ddf14bd56361ce64fcf8fd0dd30b59cfb0be953a2cfd73433d09d986` |

### 06. Formal / olmo-hybrid-7b / seed 43 / regret

- Weight record: `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/regret/adapter/adapter_model.safetensors`
- Serialized SHA-256: `cdea56ba80b71d8f75f401fb185961e06c40e797d7d05df40636d23ec30cd568`
- Optimizer updates: 54
- Initial trainable-state digest: `1c56f79fad6aeff962fe42757ae843aaf3afd813a24bbef8771a44e67a74a055`
- Final trainable-state digest: `38b1a35b2012b4e2c33c27b5617a3fb553a99b9b3a68227f6f54d28e7e0d29cf`
- Input digest: `079379c5ddf14bd56361ce64fcf8fd0dd30b59cfb0be953a2cfd73433d09d986`
- Expected utility: 0.155487467158; wrong: 0.000000000000.
- Greedy utility: 0.172375868056; wrong: 0.000000000000.

| Original evidence record | SHA-256 |
|---|---|
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/DONE.json` | `f1aa5dc28ca376428571f70b5dfa60f1b9f60ef81eceb75cef0e22da58f9dc35` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/identity.json` | `6305abe9f9202c9df674ccfa2301fb182694d3e55189a38f93133e463de82c35` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/regret/adapter/adapter_config.json` | `b575b252845f6b9711262888c5adc3a17fff1c93e7b2662db0543512484b54e5` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/regret/live_audit_rows.json` | `e3377f194ce718f91d2dce4745a1942d62b759079b4e8679e32c678cfc38f99f` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/regret/live_audit_summary.json` | `7a966c1ef33e287c1dc2cb497dc4e815c311b2539fd8c1f9176c447e0d8c4cf6` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/regret/loss.jsonl` | `6f0bd9b18e9b2aa85bdf5c1bb8fec4882e94fcea118dbb3f961951a0e3298062` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/regret/rows.json` | `15f2587a24773428582f8dba42cbd4f1bd9160010a508b9e5e7584ccdc6ea539` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/regret/train_status.json` | `bb8b8c3fe83a1292b5ae271c01d7a4f06b91a963e0291c5fc8b9c2ca3883f3bc` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/status.json` | `5b08dc1db65821b17827979ba63b0cd9957af68ad7d50768a9e9e9da896525c6` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/token_manifest.json` | `079379c5ddf14bd56361ce64fcf8fd0dd30b59cfb0be953a2cfd73433d09d986` |

### 07. Formal / qwen25-coder-7b / seed 17 / imitation

- Weight record: `qwen25-coder-7b/seed-17/attempt-1798393325976383400/imitation/adapter/adapter_model.safetensors`
- Serialized SHA-256: `ed39ea1fb48d8fd1925b2a184e2129d73aab41f57fae500ec89063a35573b0d8`
- Optimizer updates: 54
- Initial trainable-state digest: `3f03c52ea95102295fed487f390d623f57ccc89515d0bf1f87cd2b05c5c6c951`
- Final trainable-state digest: `c7cc0b853923bac57fdd9ed84aa2e6d23e7a0d3f5950361e35d0ab2c492e475e`
- Input digest: `6de6b2aec894f0384345891d062c748bb76c900994d7b05cb1e628f092963577`
- Expected utility: 0.108355513732; wrong: 0.000000000000.
- Greedy utility: 0.136959201389; wrong: 0.000000000000.

| Original evidence record | SHA-256 |
|---|---|
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/DONE.json` | `8e7101485f256a14bf925fefecd3ac76aec53f4c2b062db85313daa1877e9931` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/identity.json` | `1c1eb807eee7896dd17eb44dfe781214b32310c232d399a2216921247adeb210` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/imitation/adapter/adapter_config.json` | `731041ba135416c00f046ea42bd8a7e95bcb6c44e253fe33262a1770b01fc1d3` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/imitation/live_audit_rows.json` | `868a39da5fea75913677ce7f7b5d117e671a49b205907492d4dc18758e014e2b` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/imitation/live_audit_summary.json` | `564014e5bb5b525f93a81805244bdfccecd4185b61b2a62b23166f188c35a53c` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/imitation/loss.jsonl` | `2c1a34622b5abe02b4d115b2aece52f7d4026922a42723d958ccbf06353a91b6` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/imitation/rows.json` | `ae6f4a6d32a2e9496963012fc9fa5734977ccd6b55e7dbd0a4efdc651a15e38d` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/imitation/train_status.json` | `a04f5fc0b5e89a9ec04475f9ce0b6a7b3a6b9c58680c910d49de6311a42836d7` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/status.json` | `5eae179daed08f29017e9ec06a6559319a4db6bc560436591623058d85cac70b` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/token_manifest.json` | `6de6b2aec894f0384345891d062c748bb76c900994d7b05cb1e628f092963577` |

### 08. Formal / qwen25-coder-7b / seed 17 / regret

- Weight record: `qwen25-coder-7b/seed-17/attempt-1798393325976383400/regret/adapter/adapter_model.safetensors`
- Serialized SHA-256: `3ef63e84c28dc4748bee198b4920a20dba3fa4d9991d1983de16cb8eb6998b4d`
- Optimizer updates: 54
- Initial trainable-state digest: `3f03c52ea95102295fed487f390d623f57ccc89515d0bf1f87cd2b05c5c6c951`
- Final trainable-state digest: `23dc0d8a17ee4333a617d306f0be3320d28a1806888b5d4576a57cc492ce3b1c`
- Input digest: `6de6b2aec894f0384345891d062c748bb76c900994d7b05cb1e628f092963577`
- Expected utility: 0.140534012554; wrong: 0.000000000000.
- Greedy utility: 0.168415798611; wrong: 0.000000000000.

| Original evidence record | SHA-256 |
|---|---|
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/DONE.json` | `8e7101485f256a14bf925fefecd3ac76aec53f4c2b062db85313daa1877e9931` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/identity.json` | `1c1eb807eee7896dd17eb44dfe781214b32310c232d399a2216921247adeb210` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/regret/adapter/adapter_config.json` | `731041ba135416c00f046ea42bd8a7e95bcb6c44e253fe33262a1770b01fc1d3` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/regret/live_audit_rows.json` | `e3377f194ce718f91d2dce4745a1942d62b759079b4e8679e32c678cfc38f99f` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/regret/live_audit_summary.json` | `7a966c1ef33e287c1dc2cb497dc4e815c311b2539fd8c1f9176c447e0d8c4cf6` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/regret/loss.jsonl` | `09ba8b061b94a5a3c1e1c200edd9df2cf8188336c76f7da36c8c70b91df26479` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/regret/rows.json` | `4f60f3782d762f25e50cff640f2dd19cbae35fe9a7a9686a7fbb3547008e7fc9` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/regret/train_status.json` | `661f50bf887bda8fb502a71549dd51bf171f8b71b13a792318bd6fd8e77ae861` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/status.json` | `5eae179daed08f29017e9ec06a6559319a4db6bc560436591623058d85cac70b` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/token_manifest.json` | `6de6b2aec894f0384345891d062c748bb76c900994d7b05cb1e628f092963577` |

### 09. Formal / qwen25-coder-7b / seed 29 / imitation

- Weight record: `qwen25-coder-7b/seed-29/attempt-1798394055458912807/imitation/adapter/adapter_model.safetensors`
- Serialized SHA-256: `7c8d1b817efc7b5dd7726bf9b82bfc00389f5366af8261c8ab047384683ce7af`
- Optimizer updates: 54
- Initial trainable-state digest: `d26b88880f1550e7f03faddbea5d933428727d4cc1d81e0e989a6b6b211af3b5`
- Final trainable-state digest: `d3fed544444927524c305d5ed9eb9ee5006f5e7ba008a15dbf5524e067cea236`
- Input digest: `6de6b2aec894f0384345891d062c748bb76c900994d7b05cb1e628f092963577`
- Expected utility: 0.108902686702; wrong: 0.000000000000.
- Greedy utility: 0.143461805556; wrong: 0.000000000000.

| Original evidence record | SHA-256 |
|---|---|
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/DONE.json` | `159757d22f9084622605195561de41afff3feaf630c37fbbaab751cf0a0bca5d` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/identity.json` | `1c1eb807eee7896dd17eb44dfe781214b32310c232d399a2216921247adeb210` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/imitation/adapter/adapter_config.json` | `731041ba135416c00f046ea42bd8a7e95bcb6c44e253fe33262a1770b01fc1d3` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/imitation/live_audit_rows.json` | `6e6c4da35d99cc81ae1267b08aee8cfec2cdb613a8d7a635cfeb2272fde1e600` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/imitation/live_audit_summary.json` | `3b0549d3db8c3d04c386eb7c61e4fda674655253c57adb3db1690fbdd25372a6` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/imitation/loss.jsonl` | `99aa7e877029e25d10f5b9ce37ad11c201a252e460861ba3b62cc78b0061b35a` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/imitation/rows.json` | `4e2fd22e069cf98640141fd8a0aba68e60f283c88bb6c0a5f2f0cd6d5f95d334` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/imitation/train_status.json` | `569a192452e55cf8a70738942d357a3960d2004e9e36614f5d62bcbf81a88f83` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/status.json` | `8e161b05d88728abadf8a705f90d073f55899cbeb446c95ee76a93f3d8c13040` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/token_manifest.json` | `6de6b2aec894f0384345891d062c748bb76c900994d7b05cb1e628f092963577` |

### 10. Formal / qwen25-coder-7b / seed 29 / regret

- Weight record: `qwen25-coder-7b/seed-29/attempt-1798394055458912807/regret/adapter/adapter_model.safetensors`
- Serialized SHA-256: `c641cedeea9ea17af8919c78b01aab46e0a315e622dd1590016cb95cc6fa27d1`
- Optimizer updates: 54
- Initial trainable-state digest: `d26b88880f1550e7f03faddbea5d933428727d4cc1d81e0e989a6b6b211af3b5`
- Final trainable-state digest: `9bbf8d97565c9c8ade7fd2615a8ddade4447d5322daea695aad5ef1f228a1bec`
- Input digest: `6de6b2aec894f0384345891d062c748bb76c900994d7b05cb1e628f092963577`
- Expected utility: 0.132391249497; wrong: 0.000000000000.
- Greedy utility: 0.166348090278; wrong: 0.000000000000.

| Original evidence record | SHA-256 |
|---|---|
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/DONE.json` | `159757d22f9084622605195561de41afff3feaf630c37fbbaab751cf0a0bca5d` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/identity.json` | `1c1eb807eee7896dd17eb44dfe781214b32310c232d399a2216921247adeb210` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/regret/adapter/adapter_config.json` | `731041ba135416c00f046ea42bd8a7e95bcb6c44e253fe33262a1770b01fc1d3` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/regret/live_audit_rows.json` | `8203356518c1ffa6bb6d2b87f273ed89166498052fedcd890bdd01f0a97de8ea` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/regret/live_audit_summary.json` | `6dcffe25b27b2fd11ec25b35da45d39583bbdff9d53f395e01d19fe37a46d341` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/regret/loss.jsonl` | `f95874969eb465e332dd3916ee5998808af3d659adfc423b9466ac148b6e3c09` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/regret/rows.json` | `e98b3ef76297170e673f6ed2779c942788a05602b358becedd99e1d4c7f8b151` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/regret/train_status.json` | `e4fe09099b431f4b81f3dce9897b8715d9f08ee39bfd24f57fa422ecf62ab7c1` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/status.json` | `8e161b05d88728abadf8a705f90d073f55899cbeb446c95ee76a93f3d8c13040` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/token_manifest.json` | `6de6b2aec894f0384345891d062c748bb76c900994d7b05cb1e628f092963577` |

### 11. Formal / qwen25-coder-7b / seed 43 / imitation

- Weight record: `qwen25-coder-7b/seed-43/attempt-1798394770961791012/imitation/adapter/adapter_model.safetensors`
- Serialized SHA-256: `b12885892dcb31a34d5815bc0e07b13a74d3a76e0c0b70d3f2ee437cc2fa7877`
- Optimizer updates: 54
- Initial trainable-state digest: `4310aa06b402f04b1c0a2fbc518ba9df743b6b50c55412924a28d14f71aaf2ad`
- Final trainable-state digest: `9b0d943472c6b58c93e16ed58d026e9232faad22dac692a46275afb8d6d1cd86`
- Input digest: `6de6b2aec894f0384345891d062c748bb76c900994d7b05cb1e628f092963577`
- Expected utility: 0.109695342927; wrong: 0.000000000000.
- Greedy utility: 0.142810763889; wrong: 0.000000000000.

| Original evidence record | SHA-256 |
|---|---|
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/DONE.json` | `7b136e0e15e4001510f7fee39c8eae1ab126737544fe1bd1e54b4f1667314e60` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/identity.json` | `1c1eb807eee7896dd17eb44dfe781214b32310c232d399a2216921247adeb210` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/imitation/adapter/adapter_config.json` | `731041ba135416c00f046ea42bd8a7e95bcb6c44e253fe33262a1770b01fc1d3` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/imitation/live_audit_rows.json` | `6e56fa5c143f3263106296be3d8ff07417bff84a365153636b7453f66152db10` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/imitation/live_audit_summary.json` | `f05c5e5c0be653abf9d04ba6d07b7a91f9944b8c11037aac5402951053916ac9` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/imitation/loss.jsonl` | `2a7fa2af155c8bfabac3f634a08c0de68527e393ec24f8612a6f81c90323fcb8` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/imitation/rows.json` | `a354f596e7ca69de41faaabd0073e39dab3bd37952867b8723fcf800cf235163` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/imitation/train_status.json` | `58b282be0350456ecd0e016c1fed135d4504ee65731053e110a8bc45ea17db60` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/status.json` | `b47bc4fd33ced6c8d8c9e0fc733974b78959bd713ad99a4c6a83bb9995f5a57a` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/token_manifest.json` | `6de6b2aec894f0384345891d062c748bb76c900994d7b05cb1e628f092963577` |

### 12. Formal / qwen25-coder-7b / seed 43 / regret

- Weight record: `qwen25-coder-7b/seed-43/attempt-1798394770961791012/regret/adapter/adapter_model.safetensors`
- Serialized SHA-256: `e43577e409fdb3486de5de627b6ee34b2c630f032bc2a7460b5a89b6c2d2d62f`
- Optimizer updates: 54
- Initial trainable-state digest: `4310aa06b402f04b1c0a2fbc518ba9df743b6b50c55412924a28d14f71aaf2ad`
- Final trainable-state digest: `9bc29f99a0956f76e775eee73daa1ab2a5c2dc05b76b00e60ce5741e4645a722`
- Input digest: `6de6b2aec894f0384345891d062c748bb76c900994d7b05cb1e628f092963577`
- Expected utility: 0.133279072754; wrong: 0.000000000000.
- Greedy utility: 0.162809027778; wrong: 0.000000000000.

| Original evidence record | SHA-256 |
|---|---|
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/DONE.json` | `7b136e0e15e4001510f7fee39c8eae1ab126737544fe1bd1e54b4f1667314e60` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/identity.json` | `1c1eb807eee7896dd17eb44dfe781214b32310c232d399a2216921247adeb210` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/regret/adapter/adapter_config.json` | `731041ba135416c00f046ea42bd8a7e95bcb6c44e253fe33262a1770b01fc1d3` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/regret/live_audit_rows.json` | `8203356518c1ffa6bb6d2b87f273ed89166498052fedcd890bdd01f0a97de8ea` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/regret/live_audit_summary.json` | `6dcffe25b27b2fd11ec25b35da45d39583bbdff9d53f395e01d19fe37a46d341` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/regret/loss.jsonl` | `092cc2ba58d54b00a0a0441a29061973d352a21c379f3ae1d499b6c080b3fa59` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/regret/rows.json` | `ddded7067e03d3a65b9b5d30ed3cecfc980d595b9fdee794ca0d947b7b6aec8e` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/regret/train_status.json` | `52e4766c43d73281373f8a9346343cf5bebf0e251092822ab78ee128b906083c` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/status.json` | `b47bc4fd33ced6c8d8c9e0fc733974b78959bd713ad99a4c6a83bb9995f5a57a` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/token_manifest.json` | `6de6b2aec894f0384345891d062c748bb76c900994d7b05cb1e628f092963577` |

### 13. NPU preflight / qwen25-coder-7b / seed 17 / imitation

- Weight record: `results/npu_preflight/imitation/adapter/adapter_model.safetensors`
- Serialized SHA-256: `ed39ea1fb48d8fd1925b2a184e2129d73aab41f57fae500ec89063a35573b0d8`
- Optimizer updates: 54
- Initial trainable-state digest: `3f03c52ea95102295fed487f390d623f57ccc89515d0bf1f87cd2b05c5c6c951`
- Final trainable-state digest: `c7cc0b853923bac57fdd9ed84aa2e6d23e7a0d3f5950361e35d0ab2c492e475e`
- Input digest: `7beb97c844cfe8c2f0eac845baf269280373729da5589873374204fed7b45d69`
- Expected utility: 0.101941671170; wrong: 0.000000000000.
- Greedy utility: 0.137140046296; wrong: 0.000000000000.

| Original evidence record | SHA-256 |
|---|---|
| `results/npu_preflight/identity.json` | `1c1eb807eee7896dd17eb44dfe781214b32310c232d399a2216921247adeb210` |
| `results/npu_preflight/imitation/loss.jsonl` | `2c1a34622b5abe02b4d115b2aece52f7d4026922a42723d958ccbf06353a91b6` |
| `results/npu_preflight/imitation/rows.json` | `618026f41d0840adba40ca17d2ce7baa03ae267e512f56f1cee6cc5ee13f9673` |
| `results/npu_preflight/imitation/train_status.json` | `b35bd4c7e3a1ddc448735530210daab464521b0acd7a2813cc9b9b0440470f2e` |
| `results/npu_preflight/live_audit_rows.json` | `d58fa0079e50138ec4b05c49dacb09592f2feb6351c74e9878a2f11219238b51` |
| `results/npu_preflight/live_audit_summary.json` | `d42fd011fc56ca44784d075cf1dfc8843c97096890659c3ccfcde53d7cfea82a` |
| `results/npu_preflight/status.json` | `99327234d41bfff3da12ea61a5f3d935e6100ef2954f7300c87cd4a30d1e3f5d` |
| `results/npu_preflight/token_manifest.json` | `7beb97c844cfe8c2f0eac845baf269280373729da5589873374204fed7b45d69` |

### 14. NPU preflight / qwen25-coder-7b / seed 17 / regret

- Weight record: `results/npu_preflight/regret/adapter/adapter_model.safetensors`
- Serialized SHA-256: `3ef63e84c28dc4748bee198b4920a20dba3fa4d9991d1983de16cb8eb6998b4d`
- Optimizer updates: 54
- Initial trainable-state digest: `3f03c52ea95102295fed487f390d623f57ccc89515d0bf1f87cd2b05c5c6c951`
- Final trainable-state digest: `23dc0d8a17ee4333a617d306f0be3320d28a1806888b5d4576a57cc492ce3b1c`
- Input digest: `7beb97c844cfe8c2f0eac845baf269280373729da5589873374204fed7b45d69`
- Expected utility: 0.132253360755; wrong: 0.000000000000.
- Greedy utility: 0.138673611111; wrong: 0.000000000000.

| Original evidence record | SHA-256 |
|---|---|
| `results/npu_preflight/identity.json` | `1c1eb807eee7896dd17eb44dfe781214b32310c232d399a2216921247adeb210` |
| `results/npu_preflight/live_audit_rows.json` | `d58fa0079e50138ec4b05c49dacb09592f2feb6351c74e9878a2f11219238b51` |
| `results/npu_preflight/live_audit_summary.json` | `d42fd011fc56ca44784d075cf1dfc8843c97096890659c3ccfcde53d7cfea82a` |
| `results/npu_preflight/regret/loss.jsonl` | `09ba8b061b94a5a3c1e1c200edd9df2cf8188336c76f7da36c8c70b91df26479` |
| `results/npu_preflight/regret/rows.json` | `0e278ba70104ed21c033555053d447e24a60a620963b9f667acb9a01e4d0cfe3` |
| `results/npu_preflight/regret/train_status.json` | `05d5c72254d6487bc599e28a3267df85a777c38c91c4031b36197b71dbf4de46` |
| `results/npu_preflight/status.json` | `99327234d41bfff3da12ea61a5f3d935e6100ef2954f7300c87cd4a30d1e3f5d` |
| `results/npu_preflight/token_manifest.json` | `7beb97c844cfe8c2f0eac845baf269280373729da5589873374204fed7b45d69` |

### 15. CPU reference / NumPy policy / seed 17 / imitation

- Weight record: `src/evidence_value/imitation_17_weights.npz`
- Serialized SHA-256: `b79be53e8b6c8dc92caab97460d57550de5ece2bd8b99ba1a228cdc603aa10e6`
- Greedy utility: 0.148212962963; wrong: 0.000000000000.
- Stochastic utility: 0.144721122589; wrong: 0.000000000000.

| Original evidence record | SHA-256 |
|---|---|
| `results/cpu/imitation_17_heldout.json` | `cdd6d1193f48331fa1a1b826e25ae5aa630d8840bdd4ae898c5ad786de14bb4e` |
| `results/cpu/imitation_17_training.json` | `1c44c1e7bc8d707f04153d69a98eb249764c5c5853200a96591bac9fc871a6e9` |
| `results/cpu/paired_regret_stats.json` | `f2dcfd4018b5b32a3ed00bb60dda90ae684036d708306f89d062fbae5a64ae22` |
| `results/cpu/regret_results.json` | `2658559e581c07026f9c6d915244d8bc9c3abcca0cea1bc4096449dd31c7181c` |
| `src/evidence_value/imitation_17_weights.npz` | `b79be53e8b6c8dc92caab97460d57550de5ece2bd8b99ba1a228cdc603aa10e6` |

### 16. CPU reference / NumPy policy / seed 17 / regret

- Weight record: `src/evidence_value/regret_17_weights.npz`
- Serialized SHA-256: `627f7bd50ecf44f60b6db434fcd0d7ed3e9813157aa40bbba1598017781f0991`
- Greedy utility: 0.177021990741; wrong: 0.000000000000.
- Stochastic utility: 0.173217836494; wrong: 0.000000000000.

| Original evidence record | SHA-256 |
|---|---|
| `results/cpu/paired_regret_stats.json` | `f2dcfd4018b5b32a3ed00bb60dda90ae684036d708306f89d062fbae5a64ae22` |
| `results/cpu/regret_17_heldout.json` | `6c711f584012d0ec7a4cdbc1068ed64e6af196811b29406de10424b961a4799b` |
| `results/cpu/regret_17_training.json` | `78eb439f0b65236e5d3856eae1dad8170c62a54306a00e447c9ebc2362a5660c` |
| `results/cpu/regret_results.json` | `2658559e581c07026f9c6d915244d8bc9c3abcca0cea1bc4096449dd31c7181c` |
| `src/evidence_value/regret_17_weights.npz` | `627f7bd50ecf44f60b6db434fcd0d7ed3e9813157aa40bbba1598017781f0991` |

### 17. CPU reference / NumPy policy / seed 29 / imitation

- Weight record: `src/evidence_value/imitation_29_weights.npz`
- Serialized SHA-256: `8aed71d6752f8cf1dbc4dde5f1f88e60d4b3d365879a5ba7d1eba9ef50149b9f`
- Greedy utility: 0.147509259259; wrong: 0.000000000000.
- Stochastic utility: 0.139183620887; wrong: 0.000000000000.

| Original evidence record | SHA-256 |
|---|---|
| `results/cpu/imitation_29_heldout.json` | `7c989847e4565cdc3e4f7132c722cf5e14e6f9de18b5cafd34153803e4241a9b` |
| `results/cpu/imitation_29_training.json` | `4fd8b5d98f6b5264e44f01dca0540c857026e6939efecc7ff4af96e9ba5470f3` |
| `results/cpu/paired_regret_stats.json` | `f2dcfd4018b5b32a3ed00bb60dda90ae684036d708306f89d062fbae5a64ae22` |
| `results/cpu/regret_results.json` | `2658559e581c07026f9c6d915244d8bc9c3abcca0cea1bc4096449dd31c7181c` |
| `src/evidence_value/imitation_29_weights.npz` | `8aed71d6752f8cf1dbc4dde5f1f88e60d4b3d365879a5ba7d1eba9ef50149b9f` |

### 18. CPU reference / NumPy policy / seed 29 / regret

- Weight record: `src/evidence_value/regret_29_weights.npz`
- Serialized SHA-256: `badda81f0df004f4a8047d3a79b0241f8bfaee99390d5605cd1d90bbaeb7622e`
- Greedy utility: 0.177021990741; wrong: 0.000000000000.
- Stochastic utility: 0.173132131650; wrong: 0.000000000000.

| Original evidence record | SHA-256 |
|---|---|
| `results/cpu/paired_regret_stats.json` | `f2dcfd4018b5b32a3ed00bb60dda90ae684036d708306f89d062fbae5a64ae22` |
| `results/cpu/regret_29_heldout.json` | `f2b1855529af0a89b0b3ba6dbd6adc56256a5d4f935267b8205568962c8da415` |
| `results/cpu/regret_29_training.json` | `5d8034fd954b36d4d9b55a1119e3792b8ab61967834264828ab5d87277a2f32c` |
| `results/cpu/regret_results.json` | `2658559e581c07026f9c6d915244d8bc9c3abcca0cea1bc4096449dd31c7181c` |
| `src/evidence_value/regret_29_weights.npz` | `badda81f0df004f4a8047d3a79b0241f8bfaee99390d5605cd1d90bbaeb7622e` |

### 19. CPU reference / NumPy policy / seed 43 / imitation

- Weight record: `src/evidence_value/imitation_43_weights.npz`
- Serialized SHA-256: `1ba5d036e1eda9ce923220810e36cda98d26998919bd429c872551d42cef10ff`
- Greedy utility: 0.138655092593; wrong: 0.000000000000.
- Stochastic utility: 0.135198348609; wrong: 0.000000000000.

| Original evidence record | SHA-256 |
|---|---|
| `results/cpu/imitation_43_heldout.json` | `6bee7fa165623e8ace800447968897583a722f17006b70178282a2173863edd0` |
| `results/cpu/imitation_43_training.json` | `3b0f18cdc74a1565ec5a803e767ce46ed36ac48672ec4e19b4a6dd686028a036` |
| `results/cpu/paired_regret_stats.json` | `f2dcfd4018b5b32a3ed00bb60dda90ae684036d708306f89d062fbae5a64ae22` |
| `results/cpu/regret_results.json` | `2658559e581c07026f9c6d915244d8bc9c3abcca0cea1bc4096449dd31c7181c` |
| `src/evidence_value/imitation_43_weights.npz` | `1ba5d036e1eda9ce923220810e36cda98d26998919bd429c872551d42cef10ff` |

### 20. CPU reference / NumPy policy / seed 43 / regret

- Weight record: `src/evidence_value/regret_43_weights.npz`
- Serialized SHA-256: `36be6abfce7430b657a7c966809cff6c23103b633faf3930760b6af1c2e41b64`
- Greedy utility: 0.177021990741; wrong: 0.000000000000.
- Stochastic utility: 0.173071365878; wrong: 0.000000000000.

| Original evidence record | SHA-256 |
|---|---|
| `results/cpu/paired_regret_stats.json` | `f2dcfd4018b5b32a3ed00bb60dda90ae684036d708306f89d062fbae5a64ae22` |
| `results/cpu/regret_43_heldout.json` | `818d3c3d2303012fb86640b412f135ee23d4f0c131b1333bd043bb64262f6b6d` |
| `results/cpu/regret_43_training.json` | `d36ff15f3bf453ab892bc0443f5a1ed7ab31e2314dd810cf8162df0440aa3684` |
| `results/cpu/regret_results.json` | `2658559e581c07026f9c6d915244d8bc9c3abcca0cea1bc4096449dd31c7181c` |
| `src/evidence_value/regret_43_weights.npz` | `36be6abfce7430b657a7c966809cff6c23103b633faf3930760b6af1c2e41b64` |

## 6. Backbone identity

Backbone models are upstream dependencies, not newly trained full-model checkpoints. The revision and file hashes were locked before formal evaluation.

### olmo-hybrid-7b
- Upstream: `allenai/Olmo-Hybrid-Instruct-SFT-7B`
- Revision: `15ec262d91de5a2729e445a1c190c17573239a8a`

| File | SHA-256 |
|---|---|
| `README.md` | `f9b0ba7d7022b6f23604f93750c38cbcb191efaf67da4aa53550ba60ff544e68` |
| `chat_template.jinja` | `a3d6a7ad3fde8e26fa9953d80ac30682f7d56ac1d03f3428910a4239a4e23bef` |
| `config.json` | `a14d7d23675ad129225d132f7f0e3a3b2a485aa281a4c91ac643465de62f36a0` |
| `merges.txt` | `b6fe424e334903f7fb84d3a106d9730455f4744b9fe3c21ee136d97a00e72502` |
| `model.safetensors` | `68c7ee48418b08335789f3488ac3150b4043cfe2356bf9c70c9cecd5358fa2a3` |
| `special_tokens_map.json` | `4cb2b52960bababa8ec27153831e405ef7811e3fad1226106e09c28e715cfb21` |
| `tokenizer.json` | `7738a25c46a6043a0e2e605138851baa450269ce9d800af6ca9bf6192e45510c` |
| `tokenizer_config.json` | `2650f83185864dd48845c226b06d35961af1b6c0bea883ee022e317b13fa9d7d` |
| `vocab.json` | `d8eb44d0d51f5e39c9b14825ca8bd10a2500f99c438ca81d4462f0263acd3b53` |

### qwen25-coder-7b
- Upstream: `Qwen/Qwen2.5-Coder-7B-Instruct`
- Revision: `c03e6d358207e414f1eca0bb1891e29f1db0e242`

| File | SHA-256 |
|---|---|
| `LICENSE` | `832dd9e00a68dd83b3c3fb9f5588dad7dcf337a0db50f7d9483f310cd292e92e` |
| `README.md` | `3c090be37f829adc1e4cdb78733667437732541470430ab2cd785d7f0d460077` |
| `config.json` | `c0242402ad6a13b331ea320feea8c7e3776ffb7a4eff0757b9cd667e116d9a28` |
| `generation_config.json` | `1a628a5775bc69cde01c6749a531150ca4d3189652c618a174f7077923acf3b1` |
| `merges.txt` | `599bab54075088774b1733fde865d5bd747cbcc7a547c5bc12610e874e26f5e3` |
| `model-00001-of-00004.safetensors` | `0b6f069918b07c064cbba8ae4f00f529aa9bbf84b7cdfcb7fc2694a40f6aa8ef` |
| `model-00002-of-00004.safetensors` | `c3d46733e7aa054ea7b063fbccd0a5a08446e7bd1814bef26936c5aa1331da62` |
| `model-00003-of-00004.safetensors` | `9fe45dacee087385b3d2d6dd27a7413a8a56d95f145772facc148fa86fc73446` |
| `model-00004-of-00004.safetensors` | `5aa6e5cbe642377fd441fb4e60e83cca96b2bcd9820e245b9ea06d94653f17f2` |
| `model.safetensors.index.json` | `998a078123ffc97763690de7f2a677eb89168af5eaf8a5e12e6bc24d18e25bdb` |
| `tokenizer.json` | `c0382117ea329cdf097041132f6d735924b697924d6f6fc3945713e96ce87539` |
| `tokenizer_config.json` | `959e7f1d9a1b7641a6d6ce05ca97b75c7894fcb66cbe5a040406458fb1128ee4` |
| `vocab.json` | `ca10d7e9fb3ed18575dd1e277a2579c16d108e32f27439684afa0e10b1440910` |

## 7. Complete original file manifests

These manifests preserve all source and formal result records, including training data, code, mathematical checks, individual evaluation rows, loss logs, runtime audit records and aggregate statistics.

### Source archive (153 entries)

| Logical path | SHA-256 |
|---|---|
| `.github/workflows/ci.yml` | `529b1b9235c21b23776ea0be47b432306f36ceb7dffed8c5152dac743e9789bb` |
| `.gitignore` | `73da5ed83b76ef269f78508fca2075eb7a917db72b3da43dcfd0a425366ca68f` |
| `DATA_LICENSE.md` | `f00aaa58a76e4cc6bf41dc465504c90275d7639d90b6022d12d4ff10a44947cb` |
| `LICENSE` | `43070e2d4e532684de521b885f385d0841030efa2b1a20bafb76133a5e1379c1` |
| `NOTICE` | `33cf67048b596617a6de10df7a326e298555635aea6a1b26e9c170a0f92aebd0` |
| `README.md` | `3a132085013ab36b0c829f6fbbd34e32a3fad218c6b42330e65d42bf7b5affc6` |
| `README_ZH.md` | `4573016b115b1d072880d630b44f1367a8ea9526b603ea2468728a9b9250cc71` |
| `docs/ASCEND_RUNTIME.md` | `b7ab66566c0aa985a84e1bfea202f0f9f1b45cc12671f5f6c9fbc994b1b37e6e` |
| `docs/METHOD.md` | `5559c9ace3ff694b532a137776a8d86a84d6ca80112bfb032d97480a283b79a7` |
| `docs/REPRODUCE_DATA.md` | `7d3617e958449551b92997cdeb5b675dccd916cab75bf2ce8a9fdd8dcdb24a32` |
| `formal/PREPARATION_VALIDATION.json` | `b0a24b1bf87a5b74446281e336313d8029724b0d972871ac80a18a500ccb6d9c` |
| `formal/README.md` | `722f5cb899a99f1b2aff65509764f4e3755e2c481a0b13d7749a146553206626` |
| `formal/build.log` | `e939b9ba73c6e1349924c0f8ad4394c288e91e33530552e5c6e0912b99515347` |
| `formal/formal_source_manifest.json` | `085ba002d37a546f204c7de2b5f5c3bb73ed53030554fa624ffcb4e04a24d0c5` |
| `formal/mbpp.jsonl` | `ccf64ceae9c5403bf50a044cb6d505bfd2a2963ee58338ba268fd65beab92a9f` |
| `formal/panel.json` | `01122a78e9441f2987b321bc94270a03504436d996fdbb88d7622e044b835c10` |
| `formal/prior_source_universe.json` | `28865ddec93f210c7e6dec40f61edb0fac71d35826be07bed673d9096598d047` |
| `formal/protocol.json` | `cbb5bc78a3dcd38f8b4af8e4bbf33283459df7fe62267061852003e0370a63b0` |
| `formal/supervision_formal.json` | `7ff9e0803898ad19c66262eeac845d70f922a809b7dd4c7c7afeb0d64c4e4ab5` |
| `infrastructure/REFERENCE.md` | `c1047c05c9532dab5175ce5a9ef397b8a9639ce23dc6e2ce3018ff89ec958160` |
| `infrastructure/cann85-dependencies.json` | `82971dc1025f98d8e179b5a7a82c6f4ba47ef8ba31c558c49a6d27d40e05fb6d` |
| `infrastructure/requirements-ascend.txt` | `80bf17152d3d13b453b36e80a06014de7d05e9385f35ce27b96ae9a7eadbef53` |
| `pyproject.toml` | `1070e779fed703dece3fa754a5cf65d30c178f4f39513700cfe0102249c3bcd8` |
| `reference/EvidenceValue_NPU_Preflight_910B.zip` | `636d52d734c341e3711aed47ddb63c3ae8e8d84452893fa8a928f9123bb469af` |
| `reference/README.md` | `62a7e999013c000e52a834eba30669ad687daeb4aa7ce48121b63648158e0606` |
| `reference/verified_merged_preflight_results.zip` | `f2654c720ab315ec257827858457bc1d4674b5b9cfd929444b773509eb7cf8d8` |
| `requirements.txt` | `bce93e30bd0b964d9d2183ee62df0d344fe3149074eba1304c092e96b0b0c61c` |
| `results/INFRASTRUCTURE_INTEGRATION.json` | `fbf48c8d2a464c4ede6e761a2a58d200bee8fa29945fa56531031709d14be382` |
| `results/INFRASTRUCTURE_INTEGRATION.md` | `f65aa643921ff2890f90246739a38066f92fe9eb8f40c51af03764453cfbbe3b` |
| `results/INTEGRATION_VALIDATION.json` | `a1747fd5d2cd631dcf9ec4c176d65eb8ccb14a82deec291237130ede89f00320` |
| `results/INTEGRATION_VALIDATION.md` | `16f26cb73e40c8d76f5afcac61a5fbdba574978f8456fa3246ef961800348c48` |
| `results/NAMING_VALIDATION.json` | `2e283f8ef0fc6f239b50d7d5b3809cd581675a45c28b910a68d189aa483900f2` |
| `results/README.md` | `798498fcdc51f60ca4e79d705cb05c110727e8b36ef122aba362348e0a845182` |
| `results/cpu/MATH_REPORT.md` | `5559c9ace3ff694b532a137776a8d86a84d6ca80112bfb032d97480a283b79a7` |
| `results/cpu/build.log` | `2d72a4e60d2304f7af3ac5ac47eb89e5b7463e32010e06b4d86c59b9201340aa` |
| `results/cpu/calibration_rows.json` | `470c26368eea59b268e5d62a9f7bbfc90caffda23798ac1309d45fdd40b2227f` |
| `results/cpu/development_rows.json` | `ecc31f55fe8e5bca779922da3af2440d87cabaceb7cb7ab750db6c191950e843` |
| `results/cpu/experiment.log` | `9e3e709bf96d531afab00d70a84b9944a8e2da92d16e98380eee757fd88e924c` |
| `results/cpu/factor.log` | `7d054d8dd2d336128157bfd2ca8a621ea1f6147807e382a62c616f1de11ee752` |
| `results/cpu/factor_budget3_rows.json` | `f0f2739b3643933003051133db0e475091a3cc475646260229a3fe440709936a` |
| `results/cpu/factor_results.json` | `cd6792d388476fd340996e2a3b9a07217e056fdbf9264ea0ed2d2d8ac976fe97` |
| `results/cpu/fidelity.log` | `8e3e2ad4670c0301bc6f0ccac3ebb8429c6f592b7a228804e7e2fac9e86fad90` |
| `results/cpu/fidelity_heldout_1.json` | `7eee942c3fcd25485c9cba410d13d842ce6b56f55b7765f1f6dd2b55fe140a32` |
| `results/cpu/fidelity_heldout_2.json` | `3be7b19558aa25a4b8fa731bb138e1e2a7464f855dcb748bf4be72cd2ea4ef59` |
| `results/cpu/fidelity_heldout_4.json` | `fef6233d399632552277e8917caceb3fc94dfc8cb4a6554c28c95d76312cb877` |
| `results/cpu/fidelity_heldout_8.json` | `3c65740c1aa54c91ed237ab6fc23155aa77d7be66195d1953f0455ac92f51bbc` |
| `results/cpu/fidelity_results.json` | `e526a768060394ef02045a31eeecfb31dc1b59689759ed36cab9e413df5e59cc` |
| `results/cpu/heldout_rows.json` | `2bc7d1595c8e36887005bd2f63c26d731eee7c76976b2f93d016f50c80b1b8ee` |
| `results/cpu/imitation_17_heldout.json` | `cdd6d1193f48331fa1a1b826e25ae5aa630d8840bdd4ae898c5ad786de14bb4e` |
| `results/cpu/imitation_17_training.json` | `1c44c1e7bc8d707f04153d69a98eb249764c5c5853200a96591bac9fc871a6e9` |
| `results/cpu/imitation_29_heldout.json` | `7c989847e4565cdc3e4f7132c722cf5e14e6f9de18b5cafd34153803e4241a9b` |
| `results/cpu/imitation_29_training.json` | `4fd8b5d98f6b5264e44f01dca0540c857026e6939efecc7ff4af96e9ba5470f3` |
| `results/cpu/imitation_43_heldout.json` | `6bee7fa165623e8ace800447968897583a722f17006b70178282a2173863edd0` |
| `results/cpu/imitation_43_training.json` | `3b0f18cdc74a1565ec5a803e767ce46ed36ac48672ec4e19b4a6dd686028a036` |
| `results/cpu/learned_runtime.log` | `496b94ceb08c7fa79ba0778707e933dbc2b54661f7dd9fa9ebbc3fc27dc9c2dd` |
| `results/cpu/learner.log` | `d2adda85c6fd7ea5ee8207c4e948480303652ef64b9ce8134d587bc8038e54d1` |
| `results/cpu/learner_heldout_rows.json` | `46d5556b64c604519a66d7adab91d728290691794e285b34e38e391d4750f3ba` |
| `results/cpu/learner_results.json` | `c33a0ae57cd018b4fed80440b7303a071a4c13077acccc8c3d9763701e8c6d10` |
| `results/cpu/live.log` | `b76f8059b28d1a5a8246523b518cec91fbde9f13eb9e68b84c8317c9d6009508` |
| `results/cpu/live_results.json` | `d45d170ea11674c22bbea8e700a50def05f3b025b847075bd353d4dc4087ae59` |
| `results/cpu/live_rows.json` | `14f838267835a00c01110367e559e649ebc50ed0ca630855adba8f24ad67bd9d` |
| `results/cpu/math_check.json` | `e0d808354d2ec2559bc8fb28a26bd01f74ffbd135a8d309f33bfd1933b28f0c5` |
| `results/cpu/paired_regret_stats.json` | `f2dcfd4018b5b32a3ed00bb60dda90ae684036d708306f89d062fbae5a64ae22` |
| `results/cpu/regret.log` | `43b05ff6f908d845b1d30f84151e6c69adc56aad3d79e64fff636a2149fde5d7` |
| `results/cpu/regret_17_heldout.json` | `6c711f584012d0ec7a4cdbc1068ed64e6af196811b29406de10424b961a4799b` |
| `results/cpu/regret_17_training.json` | `78eb439f0b65236e5d3856eae1dad8170c62a54306a00e447c9ebc2362a5660c` |
| `results/cpu/regret_29_heldout.json` | `f2b1855529af0a89b0b3ba6dbd6adc56256a5d4f935267b8205568962c8da415` |
| `results/cpu/regret_29_training.json` | `5d8034fd954b36d4d9b55a1119e3792b8ab61967834264828ab5d87277a2f32c` |
| `results/cpu/regret_43_heldout.json` | `818d3c3d2303012fb86640b412f135ee23d4f0c131b1333bd043bb64262f6b6d` |
| `results/cpu/regret_43_training.json` | `d36ff15f3bf453ab892bc0443f5a1ed7ab31e2314dd810cf8162df0440aa3684` |
| `results/cpu/regret_export.log` | `43b05ff6f908d845b1d30f84151e6c69adc56aad3d79e64fff636a2149fde5d7` |
| `results/cpu/regret_results.json` | `2658559e581c07026f9c6d915244d8bc9c3abcca0cea1bc4096449dd31c7181c` |
| `results/cpu/results.json` | `6d45cf14023b032dda40405cb8d849c287dc19a0a13ec288266d3bfeb8af79ca` |
| `results/cpu/supervision.log` | `597716396f4b44b66cb64b80dfbee90035f93cafb1be24fb604da428e189d522` |
| `results/npu_preflight/base/rows.json` | `e8ff5534496630eff5bb087e9ad69d7a77c7cdc7c0a4375b0b2b29e7293346f8` |
| `results/npu_preflight/console.log` | `04922ef9364d4634da5d42647846037d1ed3041c63c643a10e7590d99b2fd30c` |
| `results/npu_preflight/identity.json` | `1c1eb807eee7896dd17eb44dfe781214b32310c232d399a2216921247adeb210` |
| `results/npu_preflight/imitation/loss.jsonl` | `2c1a34622b5abe02b4d115b2aece52f7d4026922a42723d958ccbf06353a91b6` |
| `results/npu_preflight/imitation/rows.json` | `618026f41d0840adba40ca17d2ce7baa03ae267e512f56f1cee6cc5ee13f9673` |
| `results/npu_preflight/imitation/train_status.json` | `b35bd4c7e3a1ddc448735530210daab464521b0acd7a2813cc9b9b0440470f2e` |
| `results/npu_preflight/live_audit_rows.json` | `d58fa0079e50138ec4b05c49dacb09592f2feb6351c74e9878a2f11219238b51` |
| `results/npu_preflight/live_audit_summary.json` | `d42fd011fc56ca44784d075cf1dfc8843c97096890659c3ccfcde53d7cfea82a` |
| `results/npu_preflight/regret/loss.jsonl` | `09ba8b061b94a5a3c1e1c200edd9df2cf8188336c76f7da36c8c70b91df26479` |
| `results/npu_preflight/regret/rows.json` | `0e278ba70104ed21c033555053d447e24a60a620963b9f667acb9a01e4d0cfe3` |
| `results/npu_preflight/regret/train_status.json` | `05d5c72254d6487bc599e28a3267df85a777c38c91c4031b36197b71dbf4de46` |
| `results/npu_preflight/status.json` | `99327234d41bfff3da12ea61a5f3d935e6100ef2954f7300c87cd4a30d1e3f5d` |
| `results/npu_preflight/token_manifest.json` | `7beb97c844cfe8c2f0eac845baf269280373729da5589873374204fed7b45d69` |
| `results/provenance.json` | `27c42a49f7c147691a9cacb7c1d01369723bb8f23e1f11861e158199bd22b09e` |
| `run.sh` | `61bee4ff76248c802bde0cc93e9d7535fb07aff3710a7aa54b8f88c9f22025a4` |
| `run_formal.sh` | `3141e8e464efaa6edf28bb382ff9447f43e68cb52c462cdbee90a9ee07de09a6` |
| `run_verified.sh` | `92053381a316625b2a8c30a0896d8ed0d0763a7200a1aa76d5a4ba539497edbf` |
| `src/evidence_value/MBPP_README.md` | `02d63a4ffdad806c3c87b5ea2aa91e946f6eec0c2869643b09831650883f41be` |
| `src/evidence_value/__init__.py` | `e3e94551a3c74690b8a0d64c77b51476e8940cc27cf999b60b0b51ba1d448f14` |
| `src/evidence_value/core.py` | `72bdb42c2fb12f071600f2af63f83c0e6f639f8b60bfe4db08ee482474d88228` |
| `src/evidence_value/data.py` | `25d4667d7750c2c3d3aaa92b9566a600ead0ba6ec7834a877f7c3a1d5b310927` |
| `src/evidence_value/experiment.py` | `95c85daba08a200c96f3b53f3aa61378b4c3c26f7e9178baf9ffd15dab087966` |
| `src/evidence_value/export_supervision.py` | `076468b86adff9497bc76725608d02abffcbd77fbab780d1e633605a7ccd209f` |
| `src/evidence_value/factor_experiment.py` | `05f751d6a7ec1fb0c98e77447c9a74f775a7c2470d58b36a3af2440fc618c477` |
| `src/evidence_value/factor_policy.py` | `1373ebbbb4321b44680c606220ed6a79a4475abbc235db17ffa935cf6275cc8f` |
| `src/evidence_value/fidelity.py` | `3e8e042b9fe4a62d5539846fc943b5afb09052aad267035001d2dbcfb4a484b6` |
| `src/evidence_value/formal_analysis.py` | `f2e37aecf640fec5de7e76388784e326adedb83a81208eec344b6f2f91f30e58` |
| `src/evidence_value/formal_data.py` | `c65a0a06bcf6a50d2a96bd8edb144e00116b2ba51ad3648da3ea167aa3985ce0` |
| `src/evidence_value/formal_train.py` | `2824dcc80e908404f9b3efb35eaa72d977ca8847bc08ad6809a2112a02d11e9d` |
| `src/evidence_value/imitation_17_weights.npz` | `b79be53e8b6c8dc92caab97460d57550de5ece2bd8b99ba1a228cdc603aa10e6` |
| `src/evidence_value/imitation_29_weights.npz` | `8aed71d6752f8cf1dbc4dde5f1f88e60d4b3d365879a5ba7d1eba9ef50149b9f` |
| `src/evidence_value/imitation_43_weights.npz` | `1ba5d036e1eda9ce923220810e36cda98d26998919bd429c872551d42cef10ff` |
| `src/evidence_value/learn_policy.py` | `3d5dca4abd65111d7d92b6035fcaaa32072bdbd7b61a05ae56b766c1f97452c6` |
| `src/evidence_value/learned_check.py` | `31e58bf45a88e1915110f9ccae8806ecc3123689b3a89d2209a96f6080f8917d` |
| `src/evidence_value/learned_strategy.py` | `d802598855b1a5522bce24e69921bb013d783819a960d052b7cb207f5f44f8ab` |
| `src/evidence_value/live_audit.py` | `a4cf2647cc1a7bc5d9ddae192375ed572bfd9f29dd282ed3960b11ac812f7b28` |
| `src/evidence_value/live_check.py` | `07dae206d1425beea3163a6460bfa06304387d5562caa237259d48dc0bc00d3e` |
| `src/evidence_value/math_check.py` | `9803300e9b90280ac276bf437c6d0db360293d3979b2c3f9904a2cc28f5e713a` |
| `src/evidence_value/math_policy.py` | `5695820cffcddf94db8e93c48dfbbfe89c8c96a7ec05184932efb8cc77e37ad9` |
| `src/evidence_value/model_policy.py` | `d7ab30d842ee713be80fa26ec67cbe298653959b4ac3dcddabf852aca8790b4e` |
| `src/evidence_value/mutations.py` | `1d68c864e73179445b232fb52101a06dceb5707bc32e0a69c6fa227ce7676b10` |
| `src/evidence_value/panel.json` | `f54e80e1bee53b116d95cc41277a93f5643053d62ca01ef548fcb17826ba942b` |
| `src/evidence_value/policy_data.py` | `db10b93b2c01576f8d8ec255f52a8c7b64274514551a231466d8fb88a0eb7e3b` |
| `src/evidence_value/protocol.json` | `b0e458d742a3aa0270aaa602cd2a467803a527743814cc7b76b16841baf182e8` |
| `src/evidence_value/qwen_reference_model.json` | `1c1eb807eee7896dd17eb44dfe781214b32310c232d399a2216921247adeb210` |
| `src/evidence_value/regret_17_weights.npz` | `627f7bd50ecf44f60b6db434fcd0d7ed3e9813157aa40bbba1598017781f0991` |
| `src/evidence_value/regret_29_weights.npz` | `badda81f0df004f4a8047d3a79b0241f8bfaee99390d5605cd1d90bbaeb7622e` |
| `src/evidence_value/regret_43_weights.npz` | `36be6abfce7430b657a7c966809cff6c23103b633faf3930760b6af1c2e41b64` |
| `src/evidence_value/regret_learning.py` | `6b388cabea1622fe711fe0a0f05eaad57a75d238d38bf1a08ad39bc119e18a20` |
| `src/evidence_value/runtime.py` | `773cb566eb4dc83ba585e3a5ddd60ebb46402cd22798b5666bed11bdc46ff35f` |
| `src/evidence_value/source_mbpp.json` | `9c3f7130fc3e25e8a9a35f75dae173dc6be409b1f89be36d732bc9011470be81` |
| `src/evidence_value/strategy.py` | `21a187cd78ed9593d3af3727e988e078c35f0ef81b120e301092a0eeaf332f88` |
| `src/evidence_value/supervision_calibration.json` | `08249ef8ddefaba47bb8826edfd6ed646c8934c27dcf1a79ced76005f90d975d` |
| `src/evidence_value/supervision_heldout.json` | `60cbf87a166d99c0a5906279b2142f3a5f2991148b09ef7be868254c79efa244` |
| `src/evidence_value/supervision_train.json` | `f745544b8fe243e03a8a47d3f823df0a7f0f508cfba8e38d5b40100863ff11a9` |
| `src/evidence_value/train.py` | `798827e970d83ba8bcfbaac5626407ed2d4978d1ba2695f6dcf2fb19c23730bd` |
| `src/evidence_value/worker.py` | `e6222ddf0541f9e74fae093b1bee2d38fb56014e116b49b3e5f8ca2b63b21b24` |
| `tests/evidence_value_model_cpu.py` | `30733794b64c2c4cbf31900ea28d051087778448acda799ce2dc07d2df99df59` |
| `tests/evidence_value_offline.py` | `60e3680cb8b740a1274f0263815981f54eabb732b740d0d64e084d393ae79cc7` |
| `tests/test_formal.py` | `a5b2d8501fe0207a7762aa40d1ef9864362e955dea0381d951f191ed4f4d4a2e` |
| `tests/test_formal_pipeline_fixture.py` | `1e61c66f3895feed0a1059541e310defc13c006b43d18736087659d21c68609f` |
| `tests/test_infrastructure.py` | `a7f1ddd41eca4313b93196ec82320e64b348eb07cd91ae8d7f0b9b1802cfe071` |
| `tools/ascend_probe.py` | `53b611c059a6c4a4a7aa546dec1ab31b62b61294ec95d5155e54980e371dae40` |
| `tools/bootstrap_ascend.py` | `2e76db2b964e348c0f26226b06acc7c3f2485cede2f90f9b0919e5b682e75dc2` |
| `tools/bootstrap_ascend.sh` | `2a279cd281c50f08e8e80ef1445652e81b299fcc440a8fcb6dbc5bb944568bc5` |
| `tools/build_formal_data.py` | `618f113345ffe703034d7f1213ed6383e4d8067c5bcadab99db382528dc36275` |
| `tools/check.py` | `110039d1b0205f1e0dd10cd820ac3d1ebc3edfd9877462cf5d7e9c12d73bf192` |
| `tools/evidence_value_cpu.py` | `efc8779791c637c5da6d6d137c02b5dba2c78788349da45097b4bd7c747478a3` |
| `tools/evidence_value_lock.py` | `79f1bdcb7abd2aa892d4261b2f32b640a44e2c02796cd68034f6e04ef54c17d4` |
| `tools/evidence_value_pack.py` | `2b43f7086baf9e2c364cfeb77e0ff031521da3bf1d79539182f5de294373cc20` |
| `tools/formal_abi_probe.py` | `641687e8de139b862d88aa37c911c110154a10ca9c3a042e96e6e25dd57d3624` |
| `tools/formal_cann.sh` | `e488d565f6f49179146c956a750514c615f5c97350d456c241bd8e3b54c82b11` |
| `tools/formal_launch.py` | `770f24e5c66d6ecc0dda505084e1867b67744ffc4fdf08962ee9a3d360f00984` |
| `tools/formal_pack.py` | `b1a9c72b16356b8f0ab8e1de57a48a4d2fbba9fdd9bbd639d740f0cf343ba5f3` |
| `tools/formal_run.py` | `17ae5bb03ec5051c7add3f9249961916a6079af951b2c82c96397648187f6763` |
| `tools/launch.py` | `f9535aee99f6dc878f2d8f7f679e0c7e2670484abede7b14aba95f8792944684` |
| `tools/model_launch.py` | `b41fce730c5944c24ece7ccb0e3ae8f4f5ae80ea8d12ec0cea1f4da4eb02edd2` |
| `tools/prepare_model.py` | `f335abd010b83c98ab7229494aeebd43ce7b8f7d5e0d0b6c6377fc36d61ab61b` |
| `tools/runtime_profile.py` | `e07cf855b90349aceb68131be07d74557637e56dadf441ad1947f3c22a2053f2` |

### Formal results archive (169 entries)

| Logical path | SHA-256 |
|---|---|
| `baseline_outcomes.json` | `3aecebc595423b112cb61fa0a314416192b6d02d6a2e8897a0567fc2563b1cce` |
| `completed_jobs.json` | `bf329bb312ff22a78d0dbbcf9280b88e598a351bbd885a0e4582af52f11e1cc6` |
| `environment.log` | `a3a1069691824c2891ffaddef0867c7fa9087631ab36fccf550e416da65a1156` |
| `formal_per_source.json` | `9237bf12bd5f224ff0cea0f16596f4642615caba06d87ce706b45aa7a39bc903` |
| `formal_protocol.json` | `92e5a62a3c9e39e2115d248e108e80db938431bf137c945e7388ff61d2fb6eb5` |
| `formal_source_manifest.json` | `085ba002d37a546f204c7de2b5f5c3bb73ed53030554fa624ffcb4e04a24d0c5` |
| `formal_summary.json` | `2aff7f58dccebc403b4223916e53bbed28a601435523eb57e70f7850cf772269` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/DONE.json` | `af87f57973c5b383e43b8a744a1d9c644281a17d3a07f95770ac96fb20f9b7dd` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/base/live_audit_rows.json` | `73d8364c483b7c525bc3ed4ecc01f2b65bf252d00693f17e4660373db40b1be3` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/base/live_audit_summary.json` | `d8b634e1aadf3e23889e4acaccbecf8d64a8593903f2da4d04f864f34e1f6f57` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/base/rows.json` | `98e0d1f2e4a5344b8a705e1b4394a8dee465694705c5b890f7a2509b46a8c995` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/base/timing.json` | `4066df4b9b960bd13a317cdd499ae0c95ca612c6dc420dcbf31a106f7160eec2` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/console.log` | `4900f27f6ab0c56b294af034e5fa5178871781258e50ac42c848cae5f5d6bac5` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/identity.json` | `6305abe9f9202c9df674ccfa2301fb182694d3e55189a38f93133e463de82c35` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/imitation/adapter/README.md` | `4b562f5d1298cf4194a3c6807cdfea4ac2ab76d30d59cbae410ef257cf6d209b` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/imitation/adapter/adapter_config.json` | `b575b252845f6b9711262888c5adc3a17fff1c93e7b2662db0543512484b54e5` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/imitation/live_audit_rows.json` | `ac46cb7a0b32444dab6c3d6bccf74e52f97d0e7fd4229c1d45f8f08b4b5bfcbf` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/imitation/live_audit_summary.json` | `cab4b16ae4b899412aa45558bef3f16539d22b00ed54efaa27f07b5ff2c7ab9e` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/imitation/loss.jsonl` | `27d45104ebe8ad14633187c1f9b44c6535b495325db96f99712e495d41e26e81` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/imitation/rows.json` | `6bc09f5b2ad36771e786d0ca8b9bf8302cd0e57a4142e720d6dc3fe062e9167d` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/imitation/timing.json` | `02e16da6ae1de5ee2d35ac6dc8e39b05f7fc946116acd017bf381df2b903fc55` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/imitation/train_status.json` | `f206bee480a75865dfcfcdb9ff9a108f1abb2c9ccae8ef062877fa8aeac4dfb8` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/protocol.json` | `5152701ad0bf5fcdf55624fdc81da076443e866bd14771551d2780361c7839ae` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/regret/adapter/README.md` | `4b562f5d1298cf4194a3c6807cdfea4ac2ab76d30d59cbae410ef257cf6d209b` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/regret/adapter/adapter_config.json` | `b575b252845f6b9711262888c5adc3a17fff1c93e7b2662db0543512484b54e5` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/regret/live_audit_rows.json` | `8203356518c1ffa6bb6d2b87f273ed89166498052fedcd890bdd01f0a97de8ea` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/regret/live_audit_summary.json` | `6dcffe25b27b2fd11ec25b35da45d39583bbdff9d53f395e01d19fe37a46d341` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/regret/loss.jsonl` | `f6747a6ee43fba2fa299943afc6a3656306715b1a5a92b0cd00a785d221db323` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/regret/rows.json` | `ce73972b23ffea1c4475a74e656b0d78d9ed90aaec8e13d15e302204790dad4f` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/regret/timing.json` | `d9a88a586f377dd9cee9e59696acb0f16144779851286eded8abfb119480f904` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/regret/train_status.json` | `12044ff2938759d23a4c8d34f357bb2c9f700549fe3698c23a0f5bab5fbfa99e` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/status.json` | `8cec873d435c17067d1916ed2c311f714e316943b2b8230d504b1327352e9419` |
| `olmo-hybrid-7b/seed-17/attempt-1798381473221000907/token_manifest.json` | `079379c5ddf14bd56361ce64fcf8fd0dd30b59cfb0be953a2cfd73433d09d986` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/DONE.json` | `96be4d25bfe8293bf010c6425572c10536ab6709d13a0f50df78e157b8bc8194` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/base/live_audit_rows.json` | `73d8364c483b7c525bc3ed4ecc01f2b65bf252d00693f17e4660373db40b1be3` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/base/live_audit_summary.json` | `d8b634e1aadf3e23889e4acaccbecf8d64a8593903f2da4d04f864f34e1f6f57` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/base/rows.json` | `98e0d1f2e4a5344b8a705e1b4394a8dee465694705c5b890f7a2509b46a8c995` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/base/timing.json` | `06d134c7ed1a3a2bf1b94093c87cc848ecfd85ee5e221ac1b62dde48d3905a56` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/console.log` | `b1b159a4e1a2d3fe63f78878cf78f93c907d47d48641854f2a11ef994869ffcb` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/identity.json` | `6305abe9f9202c9df674ccfa2301fb182694d3e55189a38f93133e463de82c35` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/imitation/adapter/README.md` | `4b562f5d1298cf4194a3c6807cdfea4ac2ab76d30d59cbae410ef257cf6d209b` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/imitation/adapter/adapter_config.json` | `0851fffde9c8c664c30cf7ed3e2b1beda5162f2dae55d951b039674eedef29c3` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/imitation/live_audit_rows.json` | `3de4c7809e15e7284d7c9d4e26138a4ce9d26576b1098c53e1f8cd493b0e21fb` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/imitation/live_audit_summary.json` | `d8b634e1aadf3e23889e4acaccbecf8d64a8593903f2da4d04f864f34e1f6f57` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/imitation/loss.jsonl` | `4d23386d31eb370a25d5f3c30327f07aa6bc27a41a6e900916701a3de7de82aa` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/imitation/rows.json` | `e41e0ebf94e1a2a429586a4287b3d93ac131dc456377ea0fb6302cc817a355d9` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/imitation/timing.json` | `4bcc2beba1f45a78e7c12a97525ec8c710908e9241b816d502cdc2984f4eb498` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/imitation/train_status.json` | `919ebfe84884a77a9375fb1edb52db23eb23cf359d41d8cfa3b181491d197f57` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/protocol.json` | `d7e2d9637a6e0f2db34212f057d78195aa6ae489c1ac560028bfdd3ef9cf0b08` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/regret/adapter/README.md` | `4b562f5d1298cf4194a3c6807cdfea4ac2ab76d30d59cbae410ef257cf6d209b` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/regret/adapter/adapter_config.json` | `0851fffde9c8c664c30cf7ed3e2b1beda5162f2dae55d951b039674eedef29c3` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/regret/live_audit_rows.json` | `8203356518c1ffa6bb6d2b87f273ed89166498052fedcd890bdd01f0a97de8ea` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/regret/live_audit_summary.json` | `6dcffe25b27b2fd11ec25b35da45d39583bbdff9d53f395e01d19fe37a46d341` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/regret/loss.jsonl` | `c57e1835f8713e9112b48f6c8ea98188d76b4d05fe573a769c5a27aa046d30d9` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/regret/rows.json` | `ba70022ca86ff9d5d10094310de8ca907051ff794f589116b98ed8f333f7ef4f` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/regret/timing.json` | `845996d1b0cc8eb89eaa480ae3b66998df43a8151a6d3a80aec2ed92eb89ff08` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/regret/train_status.json` | `13325cf793a071ff2a6dd6baed1790fc226700643badbc4c5a104769faefc483` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/status.json` | `3931ea9db965fb097fa1a7591d1f72b4e9ddc8731ea08466f37db53edbbcd4bb` |
| `olmo-hybrid-7b/seed-29/attempt-1798385404112053771/token_manifest.json` | `079379c5ddf14bd56361ce64fcf8fd0dd30b59cfb0be953a2cfd73433d09d986` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/DONE.json` | `f1aa5dc28ca376428571f70b5dfa60f1b9f60ef81eceb75cef0e22da58f9dc35` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/base/live_audit_rows.json` | `73d8364c483b7c525bc3ed4ecc01f2b65bf252d00693f17e4660373db40b1be3` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/base/live_audit_summary.json` | `d8b634e1aadf3e23889e4acaccbecf8d64a8593903f2da4d04f864f34e1f6f57` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/base/rows.json` | `98e0d1f2e4a5344b8a705e1b4394a8dee465694705c5b890f7a2509b46a8c995` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/base/timing.json` | `f31a9e118eeb127356f53fd591de33e7a5348f18e9888858fb3174b73f141c86` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/console.log` | `5f504878db8afa326cb52e40338518153c8bcf657678f489fd8bdb5b1574aa8e` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/identity.json` | `6305abe9f9202c9df674ccfa2301fb182694d3e55189a38f93133e463de82c35` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/imitation/adapter/README.md` | `4b562f5d1298cf4194a3c6807cdfea4ac2ab76d30d59cbae410ef257cf6d209b` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/imitation/adapter/adapter_config.json` | `b575b252845f6b9711262888c5adc3a17fff1c93e7b2662db0543512484b54e5` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/imitation/live_audit_rows.json` | `b5cae9112748cc8748942400a9d98ccbc1bee56f1787cf577bb6d612d8b856e3` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/imitation/live_audit_summary.json` | `969cc24e5e5217e80c05ef5e60de945b328b173f3e6230d1318dc88a0d9d560f` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/imitation/loss.jsonl` | `30cfe02412f8380ab11255bd3bdca5fbef50fe33230271d486cfb1658e61eecb` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/imitation/rows.json` | `c0eb9a0c121e93f801a1537def201c1cc1a36219d68dbafe45ce1d587192b64f` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/imitation/timing.json` | `e40fc0e30fba2539d2adcf99d74763953271fa504163edb7aa5898dc9a38c5ad` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/imitation/train_status.json` | `55e8059f7f0eeaeb178459e878df265c9e09e0005286e37d69b279c45b2f45c3` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/protocol.json` | `56ef526a7c088e5e781add00f35e953713b8a71a15ffbb721786b0c485665e9e` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/regret/adapter/README.md` | `4b562f5d1298cf4194a3c6807cdfea4ac2ab76d30d59cbae410ef257cf6d209b` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/regret/adapter/adapter_config.json` | `b575b252845f6b9711262888c5adc3a17fff1c93e7b2662db0543512484b54e5` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/regret/live_audit_rows.json` | `e3377f194ce718f91d2dce4745a1942d62b759079b4e8679e32c678cfc38f99f` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/regret/live_audit_summary.json` | `7a966c1ef33e287c1dc2cb497dc4e815c311b2539fd8c1f9176c447e0d8c4cf6` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/regret/loss.jsonl` | `6f0bd9b18e9b2aa85bdf5c1bb8fec4882e94fcea118dbb3f961951a0e3298062` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/regret/rows.json` | `15f2587a24773428582f8dba42cbd4f1bd9160010a508b9e5e7584ccdc6ea539` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/regret/timing.json` | `7f22ba3dfb82639292898676e8bfb1519b08506fc70c05b0b30a603cd15d1b67` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/regret/train_status.json` | `bb8b8c3fe83a1292b5ae271c01d7a4f06b91a963e0291c5fc8b9c2ca3883f3bc` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/status.json` | `5b08dc1db65821b17827979ba63b0cd9957af68ad7d50768a9e9e9da896525c6` |
| `olmo-hybrid-7b/seed-43/attempt-1798389307884865115/token_manifest.json` | `079379c5ddf14bd56361ce64fcf8fd0dd30b59cfb0be953a2cfd73433d09d986` |
| `olmo_abi.json` | `ae3e44363422130cf131240b5d84b7e30d8c60fbfc7725e848e407bae797a7bf` |
| `olmo_abi.log` | `31126933435f8ca5b44589e8faf6a43584ccc39c14d41c78338a66807e10473e` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/DONE.json` | `8e7101485f256a14bf925fefecd3ac76aec53f4c2b062db85313daa1877e9931` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/base/live_audit_rows.json` | `9c6ac85f1bc30b022b9ce5cbe93479de124fe4a9949a9680c793f2ec2f5ed71b` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/base/live_audit_summary.json` | `3ee5e3402518347fda9b00fa5d81948091e298a76f565ce2258e1f3770d700f3` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/base/rows.json` | `3b37cf543bf1287efbd6d00b963d7d013ea290f292d5612d08a5629f01b6f16f` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/base/timing.json` | `beec2c84d884efe503f9a786e9b0a75495d6b7b131fed3298cb58c261cb1c9fa` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/console.log` | `e64bdda8378061c95a0483257ce9920b8504b5c80414d7b1741e147d5f029ffc` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/identity.json` | `1c1eb807eee7896dd17eb44dfe781214b32310c232d399a2216921247adeb210` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/imitation/adapter/README.md` | `a2084f3e6baf9e951ce621287ea58ac0f15f2c7799bbd5afd6ab958cf7fb0c30` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/imitation/adapter/adapter_config.json` | `731041ba135416c00f046ea42bd8a7e95bcb6c44e253fe33262a1770b01fc1d3` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/imitation/live_audit_rows.json` | `868a39da5fea75913677ce7f7b5d117e671a49b205907492d4dc18758e014e2b` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/imitation/live_audit_summary.json` | `564014e5bb5b525f93a81805244bdfccecd4185b61b2a62b23166f188c35a53c` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/imitation/loss.jsonl` | `2c1a34622b5abe02b4d115b2aece52f7d4026922a42723d958ccbf06353a91b6` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/imitation/rows.json` | `ae6f4a6d32a2e9496963012fc9fa5734977ccd6b55e7dbd0a4efdc651a15e38d` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/imitation/timing.json` | `11dbfc995c9e59d0bc3f66e6003ecd2ca171cf454c6dae9b79be24b37c46ddd7` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/imitation/train_status.json` | `a04f5fc0b5e89a9ec04475f9ce0b6a7b3a6b9c58680c910d49de6311a42836d7` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/protocol.json` | `1e08af4b0167907c7adee73021331ca7d734f97c82eea5fca18335eb435d8c3f` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/regret/adapter/README.md` | `a2084f3e6baf9e951ce621287ea58ac0f15f2c7799bbd5afd6ab958cf7fb0c30` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/regret/adapter/adapter_config.json` | `731041ba135416c00f046ea42bd8a7e95bcb6c44e253fe33262a1770b01fc1d3` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/regret/live_audit_rows.json` | `e3377f194ce718f91d2dce4745a1942d62b759079b4e8679e32c678cfc38f99f` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/regret/live_audit_summary.json` | `7a966c1ef33e287c1dc2cb497dc4e815c311b2539fd8c1f9176c447e0d8c4cf6` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/regret/loss.jsonl` | `09ba8b061b94a5a3c1e1c200edd9df2cf8188336c76f7da36c8c70b91df26479` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/regret/rows.json` | `4f60f3782d762f25e50cff640f2dd19cbae35fe9a7a9686a7fbb3547008e7fc9` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/regret/timing.json` | `807195e09038bf60453f981362691e590c264220a49fe2a99e32f8739fb807e5` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/regret/train_status.json` | `661f50bf887bda8fb502a71549dd51bf171f8b71b13a792318bd6fd8e77ae861` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/status.json` | `5eae179daed08f29017e9ec06a6559319a4db6bc560436591623058d85cac70b` |
| `qwen25-coder-7b/seed-17/attempt-1798393325976383400/token_manifest.json` | `6de6b2aec894f0384345891d062c748bb76c900994d7b05cb1e628f092963577` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/DONE.json` | `159757d22f9084622605195561de41afff3feaf630c37fbbaab751cf0a0bca5d` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/base/live_audit_rows.json` | `9c6ac85f1bc30b022b9ce5cbe93479de124fe4a9949a9680c793f2ec2f5ed71b` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/base/live_audit_summary.json` | `3ee5e3402518347fda9b00fa5d81948091e298a76f565ce2258e1f3770d700f3` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/base/rows.json` | `3b37cf543bf1287efbd6d00b963d7d013ea290f292d5612d08a5629f01b6f16f` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/base/timing.json` | `2f28145733c9ccb3ec69d930651762e5330f8652069e1d1dd2aa84036f4ad892` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/console.log` | `e41983170c7c1dd2e9ac9602b9803131df438424ba380e1498929c27c9474923` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/identity.json` | `1c1eb807eee7896dd17eb44dfe781214b32310c232d399a2216921247adeb210` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/imitation/adapter/README.md` | `a2084f3e6baf9e951ce621287ea58ac0f15f2c7799bbd5afd6ab958cf7fb0c30` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/imitation/adapter/adapter_config.json` | `731041ba135416c00f046ea42bd8a7e95bcb6c44e253fe33262a1770b01fc1d3` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/imitation/live_audit_rows.json` | `6e6c4da35d99cc81ae1267b08aee8cfec2cdb613a8d7a635cfeb2272fde1e600` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/imitation/live_audit_summary.json` | `3b0549d3db8c3d04c386eb7c61e4fda674655253c57adb3db1690fbdd25372a6` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/imitation/loss.jsonl` | `99aa7e877029e25d10f5b9ce37ad11c201a252e460861ba3b62cc78b0061b35a` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/imitation/rows.json` | `4e2fd22e069cf98640141fd8a0aba68e60f283c88bb6c0a5f2f0cd6d5f95d334` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/imitation/timing.json` | `0d1baa6deb88e0452df2a534888940ab6f990788b398d0f6163911c50844068e` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/imitation/train_status.json` | `569a192452e55cf8a70738942d357a3960d2004e9e36614f5d62bcbf81a88f83` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/protocol.json` | `b183592144a9f4307cdc01907553093e7bac8dd9e2eee2b80ff925040d9eef80` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/regret/adapter/README.md` | `a2084f3e6baf9e951ce621287ea58ac0f15f2c7799bbd5afd6ab958cf7fb0c30` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/regret/adapter/adapter_config.json` | `731041ba135416c00f046ea42bd8a7e95bcb6c44e253fe33262a1770b01fc1d3` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/regret/live_audit_rows.json` | `8203356518c1ffa6bb6d2b87f273ed89166498052fedcd890bdd01f0a97de8ea` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/regret/live_audit_summary.json` | `6dcffe25b27b2fd11ec25b35da45d39583bbdff9d53f395e01d19fe37a46d341` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/regret/loss.jsonl` | `f95874969eb465e332dd3916ee5998808af3d659adfc423b9466ac148b6e3c09` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/regret/rows.json` | `e98b3ef76297170e673f6ed2779c942788a05602b358becedd99e1d4c7f8b151` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/regret/timing.json` | `78aedc7f0b823eba12af0d632f16318a48b3100ad842e0defea35d7cb29c180a` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/regret/train_status.json` | `e4fe09099b431f4b81f3dce9897b8715d9f08ee39bfd24f57fa422ecf62ab7c1` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/status.json` | `8e161b05d88728abadf8a705f90d073f55899cbeb446c95ee76a93f3d8c13040` |
| `qwen25-coder-7b/seed-29/attempt-1798394055458912807/token_manifest.json` | `6de6b2aec894f0384345891d062c748bb76c900994d7b05cb1e628f092963577` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/DONE.json` | `7b136e0e15e4001510f7fee39c8eae1ab126737544fe1bd1e54b4f1667314e60` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/base/live_audit_rows.json` | `9c6ac85f1bc30b022b9ce5cbe93479de124fe4a9949a9680c793f2ec2f5ed71b` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/base/live_audit_summary.json` | `3ee5e3402518347fda9b00fa5d81948091e298a76f565ce2258e1f3770d700f3` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/base/rows.json` | `3b37cf543bf1287efbd6d00b963d7d013ea290f292d5612d08a5629f01b6f16f` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/base/timing.json` | `0fdc9fb7713cb4f7a501104f2e5ea21f22a7190461ebda5c85a0bfc75f47022e` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/console.log` | `32501f132bccbc790af62d64d66e5016ac7daa0bc771951aa181a8ed15d1b56c` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/identity.json` | `1c1eb807eee7896dd17eb44dfe781214b32310c232d399a2216921247adeb210` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/imitation/adapter/README.md` | `a2084f3e6baf9e951ce621287ea58ac0f15f2c7799bbd5afd6ab958cf7fb0c30` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/imitation/adapter/adapter_config.json` | `731041ba135416c00f046ea42bd8a7e95bcb6c44e253fe33262a1770b01fc1d3` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/imitation/live_audit_rows.json` | `6e56fa5c143f3263106296be3d8ff07417bff84a365153636b7453f66152db10` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/imitation/live_audit_summary.json` | `f05c5e5c0be653abf9d04ba6d07b7a91f9944b8c11037aac5402951053916ac9` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/imitation/loss.jsonl` | `2a7fa2af155c8bfabac3f634a08c0de68527e393ec24f8612a6f81c90323fcb8` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/imitation/rows.json` | `a354f596e7ca69de41faaabd0073e39dab3bd37952867b8723fcf800cf235163` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/imitation/timing.json` | `e9b66df0d78dd8e759544f9e169d8a3eab9e34eb5dc2ecf3e0e8ec10f2db6075` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/imitation/train_status.json` | `58b282be0350456ecd0e016c1fed135d4504ee65731053e110a8bc45ea17db60` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/protocol.json` | `9f04ac035ff7d9743912dea0cb7a2ca1f5a557bbf4276f7fa74a20b29a568fac` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/regret/adapter/README.md` | `a2084f3e6baf9e951ce621287ea58ac0f15f2c7799bbd5afd6ab958cf7fb0c30` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/regret/adapter/adapter_config.json` | `731041ba135416c00f046ea42bd8a7e95bcb6c44e253fe33262a1770b01fc1d3` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/regret/live_audit_rows.json` | `8203356518c1ffa6bb6d2b87f273ed89166498052fedcd890bdd01f0a97de8ea` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/regret/live_audit_summary.json` | `6dcffe25b27b2fd11ec25b35da45d39583bbdff9d53f395e01d19fe37a46d341` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/regret/loss.jsonl` | `092cc2ba58d54b00a0a0441a29061973d352a21c379f3ae1d499b6c080b3fa59` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/regret/rows.json` | `ddded7067e03d3a65b9b5d30ed3cecfc980d595b9fdee794ca0d947b7b6aec8e` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/regret/timing.json` | `3d42d588a3f02f777b62f97c4f0801b49721469dff8505bfa162842972fd00cb` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/regret/train_status.json` | `52e4766c43d73281373f8a9346343cf5bebf0e251092822ab78ee128b906083c` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/status.json` | `b47bc4fd33ced6c8d8c9e0fc733974b78959bd713ad99a4c6a83bb9995f5a57a` |
| `qwen25-coder-7b/seed-43/attempt-1798394770961791012/token_manifest.json` | `6de6b2aec894f0384345891d062c748bb76c900994d7b05cb1e628f092963577` |
| `release_manifest.json` | `fad994de2160a1924ba9961f65055b6c8a15ee673b1f0198b17e2120b96923eb` |
| `run.lock` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `study_binding.json` | `4aad7cefc68d528d6410c8228820606c4700c43389ba0568591006f6900f659e` |
| `study_status.json` | `3fc5a46e18788fb3f7a3b34991140905720fbfc1975aa14f77d17ea762231c19` |

## 8. Interpretation

The original source and result provenance is established by the archived run binding and matching file manifests. Current weight availability requires a byte-for-byte digest match. Unlocated weights are not substituted with earlier checkpoints, and no absent training artifact is reconstructed. CPU reference policies are not 7B LoRA checkpoints. The reported controlled verification results do not establish unrestricted safety or generalization.
