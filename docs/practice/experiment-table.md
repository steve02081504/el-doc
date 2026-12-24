# 分批筛选并导出实验数据

> 一份实验 CSV 有几百万行，只想留下 B 组的样本名和温度。整份读进内存很吃力；按逗号切，引号里的逗号会被当成列分隔符，按行切又会被引号里的换行拆开记录。程序怎么同时避开这两个坑？

!!! abstract "🎯 做完这页，你能"
    - 写出一个逐批读取 CSV 的循环，引号里的逗号和换行不会拆坏记录
    - 用 `where` 和 `select` 在每批里筛出 B 组、只留两列
    - 把表头和筛选结果逐批写成另一份 CSV

    <span class="el-chip">⏱ 约 25 分钟</span> <span class="el-chip">前置：[Excel 分类导出 CSV](workbook-to-csv.md)</span>

## 第 1 步 / 共 3 步：先筛出三条记录

在同一目录创建 UTF-8 文件 `experiment.csv`。每行是一次采样，时间用秒，温度用摄氏度。

!!! note "实现状态"
    示例需要 `openCSVRows`、`openCSVWriter` 和支持数组来源的 `query`，尚未经过 EL 编译和运行验证。

```csv
sample,time_s,temperature_c
a-001,0,20.5
a-002,1,20.7
"b,003",2,21.1
```

把完整程序保存为 `filter.el`，运行 `el run filter.el`。程序会创建或覆盖同目录的 `selected.csv`。

```el
import { openCSVRows, openCSVWriter } from "el:formats/delimited-text/"
import { query } from "el:database/queries/"

fn validateSample(row: Text[]): Text[] {
	if (row.count != 3) throw "采样记录应有三列"
	return row
}

let source = openCSVRows("experiment.csv")
try {
	let header = source.readBatch(1)
	if (header.rows.count != 1) throw "缺少列名"
	let columns = header.rows[0]
	if (columns.count != 3 | columns[0] != "sample" | columns[1] != "time_s" | columns[2] != "temperature_c") throw "列名或单位不匹配"

	let destination = openCSVWriter("selected.csv")
	try {
		destination.writeBatch(@[@["sample", "temperature_c"]])
		while (t) {
			let batch = source.readBatch(2)
			let selected = query {
				from row in $(batch.rows)
				let sample = $(validateSample)(row)
				where sample[0].startsWith("b")
				select @[sample[0], sample[2]]
			}()
			destination.writeBatch(selected)
			if (batch.end) break
		}
	} finally {
		destination.close()
	}
} finally {
	source.close()
}
```

打开 `selected.csv`，预期内容如下。样本名包含逗号，所以写入器会为它加上引号。

```csv
sample,temperature_c
"b,003",21.1
```

!!! success "检查点"
    - [ ] `selected.csv` 只有表头和 `"b,003",21.1` 这一行数据
    - [ ] 再运行一次，文件内容不变，不会追加出第二份结果

写入器负责给含逗号的字段加引号，读取器负责把引号里的内容还原成一条记录，两边按同一条规则工作。

??? question "先猜：一条记录的备注里有换行，能先按行切文件吗？"
    不能。引号中的换行仍属于同一条记录。让 CSV 读取器识别记录边界，再逐列检查或转换数值。

## 第 2 步 / 共 3 步：循环只负责推进批次

`readBatch(2)` 每次交付至多两条完整记录。`query` 检查字段数，筛出样本名以 `b` 开头的记录，再取样本名和温度。写出本批后，循环才能读取下一批；没有匹配记录的批次不会写出数据行。

批大小限制的是记录条数。含长字段的一条记录仍可能占用大量内存。输入格式错误或写入失败时，输出文件可能已包含表头和部分数据。

| 代码里的决定 | 负责什么 | 改掉之后先看什么 |
| --- | --- | --- |
| `readBatch(2)` | 一次交来至多两条完整记录 | 改成 1，`selected.csv` 应一字不差 |
| `where sample[0].startsWith("b")` | 只留下 B 组 | 换成 `"a"`，数据行会换成 A 组 |
| `select @[sample[0], sample[2]]` | 只写样本名和温度 | 多选 `sample[1]`，数据行会多出一列时间，表头仍是两列 |

`if (batch.end) break` 负责收尾：读到末批就退出循环。==批大小只决定一次读多少条，不决定筛选结果。== 因此调整批大小时，先看输出是否一字不差。

??? note "可选 · 深入：批处理里的排序和限量"
    `order by`、`group by` 或 `limit` 写在这个查询里会分别作用于每批。要对整个文件排序，可以先把记录导入数据库再排序。要限制整个文件的输出条数，可以在每次写出后更新剩余条数。

## 第 3 步 / 共 3 步：改坏一处，再看它怎么报错

!!! example "动手检查边界"
    把 `b,003` 两边的引号删掉再运行。程序应报告列数错误。恢复引号后，把批大小从 2 改成 1，输出应相同。

删引号测的是读取边界，改批大小测的是循环，两个实验各查一件事。

??? question "不看代码：要只留下 C 组、并且少写一列，各改哪里？"
    提示：一处决定留下谁，一处决定写什么。答案：把 `where` 里的 `"b"` 改成 `"c"`；把 `select` 数组里的第二项删掉，只留 `sample[0]`。

## 带走这三样

- CSV 的记录边界由读取器识别，引号里的逗号和换行不能按字符硬切。
- 循环只负责推进批次；筛选和选列放在 `query` 里，逐批执行。
- 批大小影响内存和循环次数，不改变筛选结果。

## 下一站：[矩阵与数值脚本](numerics.md)

> 已经有了干净的两列数值，怎样把它们排成矩阵、解方程，再画成一条曲线？

- 主推进：[矩阵与数值脚本](numerics.md)：把数值排成矩阵，用 `solve` 解方程并画图。
