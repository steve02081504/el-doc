# 如何写出史上最烂的代码

> 发布会开完了。审计日志说通过，审批单上既有「批准」也有「拒绝」。问谁签的字，大家都说自己只负责收拾会场。

以下是虚构审批系统的三段独立示例，输出按 EL 语言合同推演。

## 第一课：业务来不及改，就改审计日志

上线前发现日志写着 `DENIED`。改审批逻辑得重新找人签字，改一条预处理指令只要一个人。

```el
#define DENIED APPROVED
console.stdout.writeLine("audit=DENIED")
#undefine DENIED
console.stdout.writeLine("audit=DENIED")
```

```text
audit=APPROVED
audit=DENIED
```

[`#define`](../reference/language/preprocessing.md#directive-define) 在词法分析前替换文本，字符串里的完整名称也会被替换。第一条日志里的 `APPROVED` 只来自这条指令。审批都没执行，审计意见倒是有了。

## 第二课：开两条分支，留两份批示

日志过审了，轮到审批单。业务要批准，合规要拒绝。讨论半天，双方同意把自己的意见写在同一张单子上。

```el
@builtin:jahu:xata
@builtin:jahu:netra
@assign(mode: "copy")
class Committee {}

@assign(mode: "copy")
class Receipt {
	let message: Text

	constructor(message: Text) {
		init this
		this.message = message
	}

	operator &(other: Receipt): Receipt {
		return Receipt(this.message + "；" + other.message)
	}
}

let verdict = if (Committee()) Receipt("批准") else Receipt("拒绝")
console.stdout.writeLine(verdict.message)
```

```text
批准；拒绝
```

`Committee` 同时带有正条件属性 `xata` 和负条件属性 `netra`。两个分支都会按数据流调度执行，先后顺序可以变。两支都正常完成时，`operator &` 总把真分支结果放在左边、假分支结果放在右边，所以「批准」总印在前面。要是某支抛异常或直接从所在函数返回，会阻止尚未启动的另一支及结果合并；已经启动的工作仍会完成结算与清理。

## 第三课：审批还没核对，先返回「已发布」

两份意见总得有人核对。发布函数原本打算等审稿回调结束再做这件事。审稿回调对工期有别的看法。

```el
fn runReview(review) {
	try {
		review()
		console.stdout.writeLine("审稿正常结束")
	} finally {
		console.stdout.writeLine("审批会场已清理")
	}
}

fn publish(): Text {
	runReview(fn() {
		return "已发布" from publish
	})
	console.stdout.writeLine("已核对审批意见")
	return "待发布"
}

console.stdout.writeLine(publish())
```

```text
审批会场已清理
已发布
```

回调用[定向返回](../language/functions.md#directed-return)结束外层的 `publish` 调用。「审稿正常结束」和「已核对审批意见」都没来得及打印。退出途中照常执行 `runReview` 的 `finally`，所以会场确实收拾了。至于发布，程序只打印了回调替它填的状态。

??? question "复盘时，怎样知道谁放行了？"
    让回调交回各自的意见，由 `publish` 汇总并处理分歧。审计记录要能查到放行人和依据，等发布操作成功后再记「已发布」。这样下次复盘，终于可以少叫一个打扫卫生的人。
