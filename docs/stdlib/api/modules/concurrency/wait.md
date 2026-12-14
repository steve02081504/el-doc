# concurrency/wait.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/concurrency.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 等待、超时与显式重试 {#api-cd4959eed7964be6db5a}

源码：`src/stdlib/concurrency/wait.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/concurrency/wait.el#L1)

提供带时限的等待和显式重试操作。

## retry {#api-3a230fdd9a1aa6bd5254}

源码：`src/stdlib/concurrency/wait.el:129` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/concurrency/wait.el#L129)

仅对可安全重放的操作使用。maxAttempts 包含首次执行，默认失败后立即重试。
timeout 限制等待和后续启动，不中断已经开始的操作。
失败默认只保留首末两次异常。history: .All 保留全部异常。

```el-signature
export fn retry(work, maxAttempts: Number<min: 1, integer>, delay: TimeDiff = 0ns, timeout: TimeDiff | nil_t = nil, history: RetryHistory = .FirstAndLast)
```

### 示例：最多尝试三次

```el
// @external work: fn(): Number
let result = retry(work, maxAttempts: 3, delay: 1s)
```
