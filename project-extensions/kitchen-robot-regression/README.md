# RoboCasa 厨房操作策略逐回合回归评测系统

为厨房取物入柜任务比较两版策略，在相同布局、风格和运行预算下逐回合核对。报告同时展示成功数与具体退化种子，解决总成功率持平时难以发现局部退化的问题。

**[查看核心源码 · `scene_regression.py`](scene_regression.py)**

[test_portfolio.py](test_portfolio.py) · [baseline.json](baseline.json) · [candidate.json](candidate.json)

## 快速运行

在本仓库根目录运行。环境要求：Python 3.11 或更高版本。

```sh
python scene_regression.py baseline.json candidate.json
python -B -m unittest discover -s . -v
```

## 验证范围

离线对照两组各有两个回合的合成记录，两版均成功一次。按种子配对发现，种子 7 从成功变为失败，种子 8 从失败变为成功，两项变化在总成功数中相互抵消。

[输入格式、接口说明与更多用法](IMPLEMENTATION.md)

## 接口与来源

接口或数据格式参考 robocasa。[来源与对应版本](UPSTREAM.md)
