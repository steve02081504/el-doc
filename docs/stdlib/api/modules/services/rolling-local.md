# services/rolling-local.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/services.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 受信任的本机发布宿主。每个版本、分区使用单独的回环端口，进程参数末尾追加端口与本次启动标记。 {#api-cd786b756b02ad003830}

源码：`src/stdlib/services/rolling-local.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/services/rolling-local.el#L1)

同一服务镜像以自身版本调用 serveReleaseWorker，控制端用 localReleaseEndpoint 作为 RollingRelease 的 launch 实现。
