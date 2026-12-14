# 分领域速成手册

从你想做的东西开始。第一次写程序可以沿零基础路线走，已经会编程可以直接挑一个项目。

<div class="el-grid" markdown>
<div class="el-card" markdown>

### [第一次写程序](../beginner/index.md)

会打字、会加减乘除就能开始。从第一行代码到一个能改数据的文具采购小助手，每次坐下只推进一小节。

</div>
<div class="el-card" markdown>

### [已经会编程](../tour.md)

用 15 分钟看一遍写法，再按[学习地图](../roadmap.md)补你要用的主题。

</div>
</div>

## 选一个项目

按想看到的结果选一篇。设计笔记列出后续实现与验收条件，可单独阅读。

<div class="el-grid" markdown>
<div class="el-card" markdown>

### 桌面脚本与宏

[指定窗口按键](../practice/desktop-macros.md) · [屏幕读数](../practice/screen-reading.md) · [本机表单](../practice/local-form.md) · [命令行工具](../practice/cli-tool.md)

[读取 JSON 配置并发布报告](../practice/configured-report.md)，练习处理坏配置，再把完整结果一次替换到目标路径。

</div>
<div class="el-card" markdown>

### 单片机

[让 ESP32‑C3 的外接 LED 闪起来](../practice/microcontroller-blink.md)，读懂顶层固件、GPIO 输出和 `sleep`。

[从串口读一个字节](../practice/serial-driver.md)，用模拟数据练习试读，再看如何等待设备通知。

</div>
<div class="el-card" markdown>

### 办公与科研数据

[Excel 分类导出 CSV](../practice/workbook-to-csv.md) · [流式读实验数据](../practice/experiment-table.md) · [单位换算](../practice/units.md) · [物理计算](../practice/physics.md) · [矩阵与绘图](../practice/numerics.md)

</div>
<div class="el-card" markdown>

### 游戏开发

[二维乒乓球入门](../practice/paddle-game.md) · [计分、菜单和存档](../practice/paddle-game-full.md) · [射线命中与固定步长](../practice/aim-trainer.md)

[按发行地区控制内容与遥测](../stdlib/culture.md)

</div>
<div class="el-card" markdown>

### 形式化证明

[证明自然数加法和不等式](../practice/proofs.md)，练习记号宏、归纳和改写。

</div>
<div class="el-card" markdown>

### 计算机竞赛

[从斐波那契到 4 GiB 排序的七道题](../practice/contest.md)，从小样例起步。

</div>
<div class="el-card" markdown>

### 规则式专家系统

[井字棋](../practice/logic-game.md) · [国际象棋中马的候选走法](../practice/chess.md)

</div>
<div class="el-card" markdown>

### 神经网络训练

[文本数据集与语言模型](../practice/train-text-model.md) · [生成可复现的三维地形](../practice/train-walker.md)

</div>
<div class="el-card" markdown>

### 前端开发

[第一个 GUI 应用](../practice/gui-app.md) · [联动的控制台与展示窗口](../practice/shared-frontend.md)

</div>
<div class="el-card" markdown>

### 后端开发

[HTTP 处理器切换](../practice/backend.md) · [账户数据写入与重开](../practice/account-store.md) · [设计笔记 · 会话与模块更新](../practice/service-design.md) · [手写 JSON 解析器](../practice/json-parser.md)

</div>
</div>

## 挑不出来？

| 你手里有什么 | 从哪开始 | 大概花多久 |
| --- | --- | --- |
| 可用的 EL 工具 | [第一个程序](../getting-started.md)：先让屏幕显示一行你写的字 | 15–30 分钟 |
| 一段想自动处理的重复劳动 | [命令行工具](../practice/cli-tool.md)：读参数、检查输入、打印结果 | 约 40 分钟 |
| 一张 Excel 表 | [Excel 分类导出 CSV](../practice/workbook-to-csv.md) | 约 20 分钟 |
| 一块单片机 | [让外接 LED 闪起来](../practice/microcontroller-blink.md) | 约 8 分钟 |
| 一道竞赛题 | [竞赛七题](../practice/contest.md) | 按题挑，单题 15–30 分钟 |
| 说不清，只想先看看 | [15 分钟速览](../tour.md) | 15 分钟 |

用到陌生写法时，回看[语言指南](../language/index.md)和[标准库指南](../stdlib/index.md)。查合同或函数签名时，使用[语言参考](../reference/language/index.md)和[标准库 API](../stdlib/api/index.md)。

## 这台设备上的阅读记录

打开一篇入门或实战教程就记一次，同一篇只计一页。记录保存在当前浏览器。点击路线名，跳到其中第一篇还没打开的教程；全部看过后可以从头复习。

<div class="el-progress" data-el-progress hidden>
<p class="el-progress__resume" data-el-progress-resume hidden></p>
<div class="el-routes" data-el-routes></div>
<button class="el-progress__reset" type="button" data-el-progress-reset>清空本机阅读记录</button>
</div>
