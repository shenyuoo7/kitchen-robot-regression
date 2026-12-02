# RoboCasa 厨房操作策略逐回合回归评测系统

为厨房取物入柜任务比较两版策略，在相同布局、风格和运行预算下逐回合核对。报告同时展示成功数与具体退化种子，解决总成功率持平时难以发现局部退化的问题。

## 按随机种子复查策略退化

运行环境为 Python 3.11 或更高版本。

```sh
cd project-extensions/kitchen-robot-regression
python scene_regression.py baseline.json candidate.json
python -B -m unittest discover -s . -v
```

离线对照两组各有两个回合的合成记录，两版均成功一次。按种子配对发现，种子 7 从成功变为失败，种子 8 从失败变为成功，两项变化在总成功数中相互抵消。

## 实现与文档

- [查看核心源码 · scene_regression.py](project-extensions/kitchen-robot-regression/scene_regression.py)
- [厨房场景与机器人任务](robocasa) · [仿真回归](tests) · [运行文档](docs)
- [接口、输入格式与示例](project-extensions/kitchen-robot-regression/IMPLEMENTATION.md)

## 开源组件与许可

RoboCasa 提供厨房场景与机器人操作任务。 [RoboCasa 固定版本](https://github.com/robocasa/robocasa/tree/e1e5355827e76b937255d252d053017e9a225bbd) · [构建文档](README.upstream.md) · [许可说明](LICENSE)
