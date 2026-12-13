# services/owner-store.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/services.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 服务状态所有者的本地持久提交点 {#api-b62234bf95cf06396ac9}

源码：`src/stdlib/services/owner-store.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/services/owner-store.el#L1)

每个目录只开一个 OwnerStore，多个受信任的监督器共享它。
目录租约排除进程外写者，进程内从读围栏到提交批次始终持有同一把锁。
