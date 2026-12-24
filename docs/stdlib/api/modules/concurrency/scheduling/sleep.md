# concurrency/scheduling/sleep.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/concurrency.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 调度等待 {#api-e9f27478029d62bc6827}

源码：`src/stdlib/concurrency/scheduling/sleep.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/concurrency/scheduling/sleep.el#L1)

让当前任务等待指定时长。

## sleep {#api-12b07b6e7e15e3ac71c1}

源码：`src/stdlib/concurrency/scheduling/sleep.el:16` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/concurrency/scheduling/sleep.el#L16)

挂起当前活动指定的固定时长。时长须非负且有限，调度使用单调时钟。

```el-signature
export fn sleep(duration: TimeDiff)
```

### 示例：用法

```el
sleep(3s)
```
