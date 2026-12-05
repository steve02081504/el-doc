# 从一小段语料训练文字模型

> 训练完先别管生成的句子通不通。先回答一个更小的问题：把模型存盘再读回来，同一个提示词还能得到同一行字吗？

!!! abstract "🎯 做完这个项目，你能"
    - 在内嵌语料上训练分词器和文字模型，再改用文本数据集
    - 把权重、配置和分词器一起保存，再加载做一次生成对照
    - 区分用于生成的模型包和用于续训的检查点

    <span class="el-chip">⏱ 约 25 分钟</span> <span class="el-chip">前置：[神经网络](../stdlib/neural-networks.md)</span>

这页先走通保存与加载，再换训练数据。示例小到能读完，核对的是流程，不是生成质量。

!!! note "实现状态"
    示例采用 EL 仓库 `examples/nn/language-model.el` 的主机训练路径，尚未编译或运行。它使用小到能读完的语料和只有一层的模型。

## 用同一模型包核对保存与加载

程序一次做完四件事。先按阶段读，别从第一行背到最后一行。

| 阶段 | 在代码里找什么 | 先核对什么 |
| --- | --- | --- |
| 准备 | `corpus`、`trainBytePairTokenizer`、`DecoderConfig` | 词表上限与上下文长度 |
| 训练 | `for ..2`、`windows.batch(first, 2)`、`optimizer.update` | 每个有效批次输出一个损失值 |
| 保存与加载 | `package.save`、`package.load` | 目录里出现 `tiny.elm` |
| 生成对照 | 两次 `generateText`、`randomState: 19` | 最后一行是 `模型往返一致` |

在空目录把程序存为 `train.el`，运行 `el run train.el`。训练输出每个有效批次的损失，接着输出一段生成文本。两次生成相同则最后一行是 `模型往返一致`。目录中应出现 `tiny.elm`，可以用下面的加载调用重建模型。

```el
import { DitFloat } from "el:number/dit-float.el"
import { Tensor } from "el:numerical-computing/tensor.el"
import { AdamW } from "el:neural-networks/index.el"
import { DecoderConfig, CausalLanguageModel, LanguageModelPackage, trainBytePairTokenizer, LanguageModelWindows, GenerationOptions, generateText } from "el:neural-networks/text/index.el"

let F32 = DitFloat<sign_dits: 1, fraction_dits: 23, exponent_dits: 8, exponent_bias: 127>
let Host = Tensor<element: F32>
let Model = CausalLanguageModel<element: F32>
let Package = LanguageModelPackage<element: F32>
let upload = fn(value: Host): Host { return value }
let corpus = "春天种豆。雨后看苗。春天种豆，秋天收豆。"
let tokenizer = trainBytePairTokenizer(@[corpus], 288)
let config = DecoderConfig(tokenizer.vocabularySize, width: 8, layers: 1, heads: 2, hidden: 16, context: 24, keyValueHeads: 1)
let model = Model(config, upload, 17)
let windows = LanguageModelWindows(tokenizer.encode(corpus, t, t), config.context, config.vocabulary, tokenizer.padId)
let optimizer = AdamW<element: F32>(rate: .001, epsilon: .000001)
for ..2 {
	for (let first = 0; first < windows.count; first += 2) {
		let batch = windows.batch(first, 2)
		if (batch.validTokens == 0) continue
		let step = model.valueAndGrad(batch.inputIds, batch.targetIds, batch.shape[0], batch.shape[1], batch.lossMask)
		optimizer.update(model.weights, step.grad)
		console.stdout.writeLine(step.value.scalar())
	}
}

let readChunk = fn(borrow value: Host, offset: Number, count: Number): Host {
	let values: F32[] = @[]
	for (let index = 0; index < count; index++) values.push(value.flat(offset + index))
	return Host(@[count], values)
}
let package = Package()
package.save(config, tokenizer, model.weights, @[], readChunk, "tiny.elm", "tiny.elm.tmp")
let loaded = package.load("tiny.elm", upload)
let restored = Model(loaded.config, loaded.weights, upload, loaded.adapters)
let options = GenerationOptions(maxNewTokens: 8, contextLimit: config.context, temperature: .8, topK: 20, topP: .9, randomState: 19)
let before = generateText(model, tokenizer, "春天", upload, options)
let after = generateText(restored, loaded.tokenizer, "春天", upload, options)
if (before.text != after.text) throw "Model output changed after reload"
console.stdout.writeLine(after.text)
console.stdout.writeLine("模型往返一致")
```

分词器像一本常用组合的字典：先把文字拆成字节，再把频繁相邻出现的组合收成一个编号。`288` 是词表上限；没有可合并的重复令牌对时，实际词表会更小。

窗口像把一段话切成等长的填空练习：每个位置给出前文，要求预测下一个编号。输入和目标错开一格，补齐位置不计入损失。`windows.batch(first, 2)` 每次取两个窗口，外层 `for ..2` 表示训练两轮。

损失是预测下一个编号的误差。损失下降说明模型对这段语料的下一字预测更准；语料只有一句话，这不等于它能写出新句子。

保存时按块把主机张量交给模型包，加载后再用保存的配置和权重构造解码器。==模型包保存的是“能生成”，检查点保存的是“能接着练”。==

??? question "先猜：重新加载后马上继续训练，会和从未关掉程序一样吗？"
    不会。需要额外恢复优化器统计、分片位置和随机状态；这里的模型包只负责恢复生成所需的数据。要验证续训，记录下一批输入，并比较恢复前后各走一步所得的参数。

这次核对只覆盖生成路径：同一个提示词、同一个随机状态，两边输出逐字相同，就说明权重、配置和分词器都读回来了。它不证明模型学会了语法；换一段没见过的文字，输出可能仍然不通顺，这是小语料的限制，不是保存失败。

## 换成训练集与验证集

准备两个 UTF-8 文本文件 `train.txt` 和 `validation.txt`，每份可以包含多篇文本。按原始文档拆分训练集与验证集，把同一篇文章的重复版本留在同一份。先用短语料核对训练、生成和文件保存，再把程序中的语料改为：

```el
import { readFileAs } from "el:filesystem/"
import { formats } from "el:formats/"
```

把导入放在文件顶部，把 `let corpus = …` 替换为 `let corpus = readFileAs(formats.Text, "train.txt")`。分词器只在训练集上拟合。验证时复用同一个分词器，把验证文本编码为新窗口，只读损失且不更新权重；用有效 token 数加权汇总各批损失。文本较多时，按源文档分片，明确段落之间的分隔符，记录数据版本、分片顺序、随机种子、上下文长度和模型配置。整文件读取示例适合小规模试跑，大数据训练需要分片数据读取和明确的检查点。

??? question "回想：验证时为什么不能再用验证集拟合一次分词器？"
    不能。验证集必须用训练集拟合出的同一个分词器编码；重新拟合会换一套编号，损失就对不上。提示：看上一段里的“分词器只在训练集上拟合”。

两份文件的分工是：训练集决定参数往哪走，验证集只回答模型在新文字上有多准。

!!! example "检查数据确实参与了训练"
    保留固定的验证集，用两份不同的训练文本各跑一次。核对训练窗口数和模型包能成功生成，再记录各自的验证集损失。把验证样本混进训练文本会破坏这个比较。

## 带走这三样

- 分词器的词表大小是上限，实际大小由语料里还能合并出多少重复组合决定。
- 模型包保存生成所需的配置、分词器和权重；续训还要另存优化器状态、随机数状态和数据位置。
- 保存与加载的验收不看“读起来像不像”，看同一提示词、同一随机状态下两次生成是否逐字相同。

## 下一站：[在随机三维场景中训练小人走路](train-walker.md)

> 文字模型只需要上一段文字当输入；走路小人还要知道身体和地形。同一个训练循环，换掉环境后哪些部分能原样复用？

把文本窗口换成环境步进，分别核对模型、环境和随机种子的恢复。
