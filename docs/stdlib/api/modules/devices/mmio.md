# devices/mmio.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/devices.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 真实 MMIO 设备的协议接线 {#api-7790a449b9ae658c877a}

源码：`src/stdlib/devices/mmio.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/devices/mmio.el#L1)

将设备寄存器布局接到已经映射的地址范围。映射所有者负责在每次读取和写入期间保持该范围有效。
