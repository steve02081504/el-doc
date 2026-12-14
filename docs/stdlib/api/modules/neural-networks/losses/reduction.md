# neural-networks/losses/reduction.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/neural-networks.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 损失归约 {#api-13721eda97cbd4a4bf2e}

源码：`src/stdlib/neural-networks/losses/reduction.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/neural-networks/losses/reduction.el#L1)

保留逐元素损失，或将它们汇总为总和或均值。

## reduceLoss {#api-071d1875e8a548a9528d}

源码：`src/stdlib/neural-networks/losses/reduction.el:15` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/neural-networks/losses/reduction.el#L15)

按 none、sum 或 mean 规则归约损失张量。

```el-signature
export fn reduceLoss(loss, reduction: LossReduction = .Mean)
```

**参数**：loss 待归约的损失张量。

**参数**：reduction 归约方式，默认 mean。

**返回值**：none 时返回原形状张量，sum 或 mean 时返回 rank-zero 张量。

### 示例：对逐元素损失求和

```el
// @external loss: Tensor<element: Number>
let total = reduceLoss(loss, .Sum)
```
