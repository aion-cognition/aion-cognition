# A local language-model adapter trial

**Local specialization worked on the training distribution, but the resulting adapter is not a dependable general evidence assessor.** Strict test passes rose from 15/72 to 43/72. Performance on identifying the approver fell to zero, and improvement on the separate transfer set was small.

This is the first language-model weight update in this research. It extends the earlier inference-only probes. The adapter and every experiment artifact remain under `research/experiments/adaptation`.

## Fixed experiment

| Item | Configuration |
| --- | --- |
| Base | `mlx-community/Qwen3-1.7B-4bit` |
| Base revision | `3b1b1768f8f8cf8351c712464f906e86c2b8269e` |
| Runtime | MLX-LM 0.31.3, MLX 0.32.2, Transformers 5.17.0 |
| Training | QLoRA, rank 8, last 8 layers, scale 16 |
| Optimizer | Adam, learning rate 0.0001, batch size 2 |
| Budget | 80 updates, fixed before evaluating the baseline |
| Loss | Completion tokens only; non-thinking template in training and inference |
| Checkpoint | Final step 80, not selected using test results |
| Decoding | Greedy, 96 output tokens, no JSON grammar |
| Host | Apple M4 Pro, 24 GiB unified memory |

The [official MLX-LM guide](https://github.com/ml-explore/mlx-lm/blob/main/mlx_lm/LORA.md) documents adapter training over quantized bases. The experiment used its training implementation through [local_adapter.py](experiments/adaptation/local_adapter.py).

The base checkpoint stayed frozen. The adapter contains **2,490,368 trainable parameters**, counted from its saved tensor shapes. Its weights occupy 9,973,395 bytes, including the file header.

The [dependency snapshot](experiments/adaptation/requirements-snapshot.txt) records the isolated environment's installed package versions. Use `uv run --no-project --python 3.11 --with-requirements research/experiments/adaptation/requirements-snapshot.txt` before the same Python commands for a more tightly pinned rerun.

Training took 113.47 seconds. MLX reported 3,295,550,014 peak allocated bytes, about 3.30 decimal GB. This excludes other processes and should not be read as total machine memory use.

Validation loss on the configured validation batches decreased from 2.863 to 0.059. That numerical improvement did not eliminate downstream failures. Settings and measurements are in the [training manifest](experiments/adaptation/training-manifest.json) and [adapter manifest](experiments/adaptation/adapter-manifest.json).

## Data and source boundaries

[build_data.py](experiments/adaptation/build_data.py) creates 36 fictional episode families. Each contains explicit source records and six questions: current policy, historical policy, approver identity, established finding, transferable lesson, and missing information.

| Split | Source families | Cases |
| --- | ---: | ---: |
| Training | 24 | 144 |
| Validation | 6 | 36 |
| Test | 6 | 36 |

Every descendant of an episode family stays in its split. Candidate IDs are opaque hashes and candidate order is shuffled. The query does not receive the gold labels.

The sources and labels come from the same authored templates. Project names and episodes differ across splits, but the task templates are shared. This tests limited generalization to new source families, not broad language understanding.

The [data manifest](experiments/adaptation/data-manifest.json) records split membership and hashes. The source records are synthetic; they are not observations imported from Aion.

## Measured changes

Each of the 36 test cases ran in both normal and reversed candidate order. A strict pass requires valid output, the exact gold evidence set, and the correct direct/analogy/insufficient category.

| Test slice | Base | Adapter |
| --- | ---: | ---: |
| Current policy | 5/12 | 7/12 |
| Historical policy | 0/12 | 9/12 |
| Who approved the deployment | 2/12 | 0/12 |
| Established outage finding | 4/12 | 8/12 |
| Transferable lesson | 4/12 | 7/12 |
| Missing information | 0/12 | 12/12 |
| All test cases | 15/72 | 43/72 |

Invalid output fell from 34/72 to 7/72. Some improvement therefore came from learning the required interface, not necessarily better evidence interpretation. The base often returned a single ID as a string where the interface required a list.

The role regression was semantic. The adapted model returned insufficient information for most approver questions even when the source explicitly named the approver. Correct abstention on absent information and excessive abstention on available information moved in opposite directions.

Normal-order strict passes changed from 8/36 to 23/36. Reversed-order passes changed from 7/36 to 20/36. The two orders reuse the same underlying cases and are not independent samples.

## Transfer check

The earlier 13 handwritten questions provide a different wording and content check. Their previous retrieval candidates were preserved, but their descriptive IDs were replaced with opaque IDs. This set was not used for training or checkpoint selection.

| Metric across both orders | Base | Adapter |
| --- | ---: | ---: |
| Strict passes | 8/26 | 9/26 |
| Correct evidence set | 10/26 | 13/26 |
| Correct decision category | 14/26 | 13/26 |
| Invalid output | 3/26 | 4/26 |

The transfer cases were already known from earlier research, so they are not a sealed external benchmark. They still reveal that the large improvement on generated templates did not carry over uniformly.

The transfer scorer accepts either individually relevant recovery lesson or their combination for the earlier multi-evidence analogy case. Those accepted sets were declared before evaluating this adapter on the transfer set.

Raw results:

- [Base test](experiments/adaptation/baseline-test.json) and [adapted test](experiments/adaptation/adapted-test.json).
- [Base transfer](experiments/adaptation/baseline-transfer.json) and [adapted transfer](experiments/adaptation/adapted-transfer.json).

## Consequences for the architecture

A local adapter can change useful behavior with a modest training budget. It can also strengthen one behavior while damaging a neighboring one. Lower validation loss and higher aggregate accuracy are insufficient promotion criteria.

The present adapter should not become a general assessor. It suggests narrower experiments: an abstention specialist, separate role-sensitive training, or role-specific adapters sharing one base. Each would need its own independent tests.

The [promotion review](experiments/adaptation/promotion-review.json) records that decision and the per-skill counts. It is a research judgment, not a production deployment gate that was executed.

The recursive improvement loop needs per-skill retention checks and a transfer set. A training scheduler rewarded only for average template accuracy would accept this candidate too readily. A scheduler that accounts for approver errors and limited transfer has grounds to reject it.

Future trials should compare constrained decoding before and after training, richer source-disjoint examples, and dedicated role labels. These would separate interface learning, semantic learning, and negative transfer. This pass deliberately did not tune another adapter after seeing these test failures.

## Reproduce

From `aion-cognition`:

```sh
/usr/bin/python3 research/experiments/adaptation/build_data.py
/usr/bin/python3 research/experiments/adaptation/build_transfer.py
uv run --no-project --python 3.11 --with 'mlx-lm[train]==0.31.3' python research/experiments/adaptation/local_adapter.py baseline --split test --output /tmp/aion-base-test.json
uv run --no-project --python 3.11 --with 'mlx-lm[train]==0.31.3' python research/experiments/adaptation/local_adapter.py train
uv run --no-project --python 3.11 --with 'mlx-lm[train]==0.31.3' python research/experiments/adaptation/local_adapter.py adapted --split test --output /tmp/aion-adapted-test.json
```

Use `--split transfer` for the separate check. The pinned base downloads into the normal Hugging Face cache; training data remains local. The training command writes the experiment's adapter directory and would replace that run's current adapter files.

The adapter binaries are present locally and excluded from Git by the experiment's `.gitignore`. Their checksums and configuration are retained for review. No running Aion model or index was changed.
