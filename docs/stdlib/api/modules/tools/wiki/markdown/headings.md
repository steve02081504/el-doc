# tools/wiki/markdown/headings.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../../categories/tools.md) · [模块索引](../../../../modules.md) · [符号索引](../../../../symbols.md)

## Wiki Markdown 标题识别与隐式锚点生成 {#api-a5f5bbe20b51f76bbd71}

源码：`src/stdlib/tools/wiki/markdown/headings.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/tools/wiki/markdown/headings.el#L1)

识别 ATX / Setext 标题，执行 NFKD 兼容分解生成 ASCII 片段，并在页内分配不与显式 ID 冲突的唯一隐式锚点。
