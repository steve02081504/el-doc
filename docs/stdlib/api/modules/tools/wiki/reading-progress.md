# tools/wiki/reading-progress.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/tools.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## Wiki 本机阅读进度与任务清单持久化 {#api-26b91ed2aa1b448a9d5e}

源码：`src/stdlib/tools/wiki/reading-progress.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/tools/wiki/reading-progress.el#L1)

通过相邻合作锁与原子文件替换保存当前续读页面、课程与任务项勾选状态，
摘要完全基于基数原生 `DefaultHash`，不写死固定长度的二进制哈希假设。
