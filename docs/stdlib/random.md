# 按随机顺序遍历，不重复也不漏项

> 歌库里有一亿首歌。要随机播完一轮，需要先把一亿个编号排好再存起来吗？

!!! abstract "🎯 读完这页，你能"
    - 根据任务选择随机抽取、原地洗牌或乱序遍历
    - 用游标逐个取出不重复的编号，并把新编号加进当前这一轮

    <span class="el-chip">⏱ 约 5 分钟</span> <span class="el-chip">前置：[控制流](../language/control-flow.md)</span>

## 先把四首歌播一遍

给歌编号 0 到 3，把下面的程序保存为 `playback.el`，运行 `el run playback.el`。[`rand.shuffledIndices(4)`](api/modules/random/index.md#api-91c9072a9c71ddebd990) 创建一个游标。游标记住遍历进度，每次循环给你一个编号。在播放器里，这个编号用来查歌。

```el
import { rand } from "el:random/index.el"

let order = rand.shuffledIndices(4)
for (let songIndex in order) {
	console.stdout.writeLine(songIndex)
}
```

预期会打印四行，0、1、2、3 各出现一次，次序可以不同。一轮耗尽后，直接调用同一个游标的 [`next()`](api/modules/random/shuffled-indices.md#api-b0b947830c349ff074e0) 会返回 `nil`。下面的例子用它只取一首。

??? question "如果每首都用 `rand.between(0, 3)` 来选呢？"
    每次都从四个编号里抽，可能得到 2、2、0、2。如果已有一份小歌单，且可以改动数组顺序，也可以用 `rand.shuffle(songs)` 原地打乱，再从头读。游标适合曲库能按编号读取、又不想先生成一份乱序编号表的情况。

## 播到一半，把两首新歌加进来

把曲库新增的两首歌编号为 4 和 5，再给同一个游标调用 [`append(2)`](api/modules/random/shuffled-indices.md#api-789767186c16ebfcb7b6)。参数是新增数量。游标会把新编号和旧编号中还没读到的三个一起打乱。

```el
import { rand } from "el:random/index.el"

let order = rand.shuffledIndices(4, seed: 72)
console.stdout.writeLine("先播 ", order.next())

order.append(2)
console.stdout.writeLine("还剩 ", order.remainingHint().exact, " 首")
for (let songIndex in order) {
	console.stdout.writeLine(songIndex)
}
```

把这段完整程序替换进 `playback.el` 再运行。预期第一行的编号在 0 到 3 之间，第二行是 `还剩 5 首`。接下来的五行里，4 和 5 都会出现，第一行选中的编号不会再出现。曲库里的编号要保持稳定：如果删除一首歌就会让后面所有歌的编号前移，这些行号就不能直接当曲目编号。

!!! example "只改一次追加数量"
    把 `append(2)` 改成 `append(1)`。预期先播的编号保持一致，剩余数量变成 4，新增编号只有 4。

## 复现时，记住种子和追加时机

上面的 `72` 是种子。省略种子时，`rand` 从共享随机流抽取一个。要重放一次遍历，用同一个种子、同一个初始数量，并在读到相同进度时追加同样的批次。要复现到具体哪首歌，编号与曲目的对应关系也要一致。

??? note "游标怎么做到不存整张编号表？"
    种子决定位置到编号的置换。比如位置 0、1、2、3 对应编号 2、0、3、1；取过前两项，下次从位置 2 算起即可。每个编号在置换中恰好出现一次，游标不用记录已读集合。

    当前实现对每个排列阶段保存固定数量的整数，整数所占空间随数值大小而变。追加后可能要保留旧阶段的映射；多次边读边追加会增加映射所占空间，也可能让一次取号经过多个阶段。曲库本身仍需要能按编号读取。

    不重复是遍历保证。这种伪随机置换不保证所有排列等概率，适用于打散训练样本或测试用例的执行顺序。密钥、令牌和有公平性要求的抽签需要各自适用的随机方案。

## 下一站

如果数据已经在内存里，怎么逐项读取或变换？见[集合与文本](collections.md)。
