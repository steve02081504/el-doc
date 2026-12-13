# game/lighting.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/game.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 多空间渐进光照 {#api-a962f25a540747837228}

源码：`src/stdlib/game/lighting.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/lighting.el#L1)

颜色使用线性 RGB。漫反射用余弦加权的半球平均值，点光强度已除以 π。
空间和采样点是不可变的修订身份。快照由调用方在所有相关读者结束后关闭。
