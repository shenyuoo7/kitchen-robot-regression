# RoboCasa 厨房操作策略逐回合回归评测系统

为厨房取物入柜任务比较两版策略，在相同布局、风格和运行预算下逐回合核对。报告同时展示成功数与具体退化种子，解决总成功率持平时难以发现局部退化的问题。

## 系统源码

系统采用 [robocasa](https://github.com/robocasa/robocasa/tree/e1e5355827e76b937255d252d053017e9a225bbd) 的源码快照，点击下列目录或文件即可查看实现。

- [厨房场景与机器人任务](robocasa)
- [仿真回归](tests)
- [运行文档](docs)

[原工程构建与运行说明](README.upstream.md)

## 本仓库扩展

**[查看核心源码 · `scene_regression.py`](project-extensions/kitchen-robot-regression/scene_regression.py)**

[扩展说明、输入样例及运行步骤](project-extensions/kitchen-robot-regression/README.md)。运行其中命令前，将当前目录切换到 `project-extensions/kitchen-robot-regression`。

