# collections/trees/fibonacci-heap.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 可合并的斐波那契最小堆 {#api-fe2962b59d2f3a750ddf}

源码：`src/stdlib/collections/trees/fibonacci-heap.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/trees/fibonacci-heap.el#L1)



## FibonacciHeap {#api-aa6dbe628137e8d81918}

源码：`src/stdlib/collections/trees/fibonacci-heap.el:93` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/trees/fibonacci-heap.el#L93)

键按 < 排序，入堆后只能通过 decreaseKey 改变顺序。等键出堆顺序不保证。
peek 和 pop 返回只读键值条目。空堆取值、增键、失效或异堆句柄抛出 RangeError。
meld 清空来源堆并转移句柄。比较和复制期间不得重入修改参与操作的堆。

```el-signature
export fn FibonacciHeap(key: type, value: type): type
```

**返回类型**：[`type`](../../../../../reference/language/types.md)

### 示例：降键

```el
let heap = FibonacciHeap<key: Number, value: Text>()
let task = heap.push(5, "task")
heap.decreaseKey(task, 1)
let first = heap.pop()
```
