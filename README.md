# RoboCasa 厨房操作策略逐回合回归评测系统

厨房机器人把物体从台面移入橱柜后，还要让夹爪离开物体，RoboCasa 的 `PickPlaceCounterToCabinet` 任务才判成功。评测两版策略时，即使总成功数一样，失手的也可能是不同场景。本项目读取基线和候选策略各自保存的回合结果，按运行条件找出哪些回合退化、哪些改善，让评测人员能定位需要回看的那次操作。

## 同为两回合成功一次，哪次需要复查

两份样例都使用布局 11、风格 14，每回合最多 300 步，每份都列出种子 7 和 8 的回合结果。按任务、布局、风格、种子和步数预算配对，得到以下结果。

| 种子 | 基线 | 候选 | 报告内容 |
| --- | --- | --- | --- |
| 7 | 成功 | 失败 | 记入 `regressions`，保留候选行的录像路径 `replays/7.mp4`。 |
| 8 | 失败 | 成功 | 种子 8 进入 `improvements`。 |

这一组返回 `n = 2`，`baseline_success` 与 `candidate_success` 都为 1。录像字段是样例记录中的路径，命令只比较两份合成 JSON。真实仿真可以把每回合的成功标记和实际保存的视频路径写入同样的记录。

## 从仓库根目录比较回合

使用 Python 3.11 或以上版本运行。

```sh
cd project-extensions/kitchen-robot-regression
python scene_regression.py baseline.json candidate.json
python -B -m unittest discover -s . -v
```

两份记录可以采用不同的行顺序，重复的回合或仅出现在一侧的回合会使比较终止。若需要核对两次环境重置是否得到同一状态，可以在两侧记录 `initial_state_id` 并填入重置状态摘要，两边的值必须相同。样例省略该字段，比较依据是任务、布局、风格、预算和种子。
