# scene_regression

Run the sample comparison from the repo root.

```bash
python portfolio/scene_regression.py portfolio/baseline.json portfolio/candidate.json
python -B -m unittest discover -s portfolio -v
```

For captured rollout results, record the task passed to the RoboCasa environment, its layout and style IDs, seed, step budget, and Boolean success, plus an optional video path. Pass the seed and the single layout/style combination to `create_env` and record the evaluator's `info["success"]`. Set the optional `initial_state_id` to a hash of the captured reset state in both runs when an exact reset check is needed. The sample rows and video paths are synthetic; this tool consumes results without running the simulator.

Upstream contract reference: [robocasa/utils/env_utils.py 的 create_env、run_random_rollouts 与 PickPlaceCounterToCabinet 任务](https://github.com/robocasa/robocasa/tree/e1e5355827e76b937255d252d053017e9a225bbd).
