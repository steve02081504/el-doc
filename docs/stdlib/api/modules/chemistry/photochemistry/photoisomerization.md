# chemistry/photochemistry/photoisomerization.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/chemistry.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 光致顺反异构化动力学求解模型 {#api-7c32f0b6d608f0c5fb7b}

源码：`src/stdlib/chemistry/photochemistry/photoisomerization.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/chemistry/photochemistry/photoisomerization.el#L1)

将守恒体系约化为一维标量刚性 ODE（xCis = 1 - xTrans），单次积分并通过密输出段插值采样轨迹与溶液颜色。
