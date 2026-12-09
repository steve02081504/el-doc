# 如何写出史上最烂的代码

> 发布会先开。审批报告同时写着「批准」和「拒绝」。复盘问是谁放行的？日志显示：已清理。

恭喜购买《企业级审批系统：责任在编译期消失》。三分钟速成，附三段 EL。以下是反串，审批纯属虚构；结果按语言合同推演，不是本站实跑记录。

## 第一课：改判决嫌麻烦，先改证词

同事说日志里出现了 `DENIED`。不要改业务。只要在日志上方定义一句「凡写拒绝，一律读作批准」，下面那行一个字也不用动。

```el
#define DENIED APPROVED
console.stdout.writeLine("audit=DENIED")
#undefine DENIED
console.stdout.writeLine("audit=DENIED")
```

按预处理规则，这两行长得一模一样，交出的口供却不一样：

```text
audit=APPROVED
audit=DENIED
```

要点是 `#define` 在词法分析之前做文本替换，字符串里的完整名字也照换。「这行我没改」完全属实，下一句最好别问。正经项目里，审批状态应来自一个可以追到定义的值，不该由日志上方飘着的[预处理指令](../reference/language/preprocessing.md)决定。

## 第二课：别再争走哪个分支，两个都走

普通语言的 `if` 只能给一份审批意见。EL 可以让一个类型同时带正条件 `xata` 和负条件 `netra`。合规和业务各出一份，谁都不得罪。遇到互相矛盾的结果，拿合并运算符糊在一起，就有了统一口径。

```el
@builtin:jahu:xata
@builtin:jahu:netra
@assign(mode: "copy")
class Committee {}

@assign(mode: "copy")
class Receipt {
	let message: Text
	constructor(message: Text) { init this; this.message = message }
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

两个分支都能跑，不承诺谁先执行；都正常完成后，合并仍以真分支结果为左操作数、假分支结果为右操作数。要是第一个跑的分支提前退出，另一个和合并都可能不发生。真要记录两方意见，把「两方都反对」和「两方互相矛盾」作为不同状态；别把有副作用的发货和退款都塞进去。[多态条件](https://github.com/steve02081504/el/blob/master/docs/spec/20-language-foundations.md#24-多态条件不是-bool-的别名)不是普通布尔值的别名。

## 第三课：让审稿回调替发布函数下班

一次普通的 `return` 只能让自己下班。要当架构师，就要让审稿回调帮两层外面的函数下班。为了显得系统运行正常，把清理日志留着。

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

合同履行得非常好：该清理的清理了，不该核对的一句都没核对。`return ... from publish` 退出的是这次仍在执行的 `publish`，不是回调，也不是 `runReview`；中间的 `finally` 照常执行。它不能跨独立任务，也不能把已经结束的调用复活。想让审批流程能审计，让回调交回决定，由 `publish` 自己选何时返回。详见[定向返回](../language/functions.md#directed-return)。

## 毕业考核：请找出唯一负责发布的函数

走读源码、预处理结果、两份审批回执和清理日志。然后答一道送分题：**哪一行完成了「已核对审批意见」？**

??? question "查看验收答案"
    没有一行。那句日志只存在于源码里。至于发布，审批系统的第一个客户就是审批系统自己。
