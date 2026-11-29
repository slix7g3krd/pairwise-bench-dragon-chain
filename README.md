# pairwise-bench-dragon-chain

## 领域

游戏、图形与多媒体

## 主题

板凳龙的链式约束与整链碰撞

## 说明

约束按子步迭代、铰链按位置级联求解、碰撞按整链扫掠。

初始状态下 `game/benchdragon.py` 中所有函数抛出 `NotImplementedError`，测试全部失败。
修复实现后运行：

```bash
python -m pytest -q
```

期望全部通过。
