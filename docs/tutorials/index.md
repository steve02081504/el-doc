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

每个项目都能独立打开，不需要先读完别的。页面开头会写清读完能做什么、大约花多久；做不完就停在检查点，下次接着来。

<div class="el-grid" markdown>
<div class="el-card" markdown>

### 桌面脚本与宏

[定时按键、识图补药与登录](../practice/desktop-macros.md) · [命令行工具](../practice/cli-tool.md)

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

[二维乒乓球入门](../practice/paddle-game.md) · [计分、菜单和存档](../practice/paddle-game-full.md) · [三维瞄准练习器](../practice/aim-trainer.md)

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

[井字棋](../practice/logic-game.md) · [国际象棋](../practice/chess.md)

</div>
<div class="el-card" markdown>

### 神经网络训练

[文本数据集与语言模型](../practice/train-text-model.md) · [随机三维场景与步态训练](../practice/train-walker.md)

</div>
<div class="el-card" markdown>

### 前端开发

[第一个 GUI 应用](../practice/gui-app.md) · [联动的控制台与展示窗口](../practice/shared-frontend.md)

</div>
<div class="el-card" markdown>

### 后端开发

[本机 HTTP、账户与热更新](../practice/backend.md) · [手写 JSON 解析器](../practice/json-parser.md)

</div>
</div>

## 挑不出来？

| 你手里有什么 | 从哪开始 | 大概花多久 |
| --- | --- | --- |
| 一台电脑，和一点好奇 | [第一个程序](../getting-started.md)：先让屏幕显示一行你写的字 | 15–30 分钟 |
| 一段想自动处理的重复劳动 | [命令行工具](../practice/cli-tool.md)：读参数、检查输入、打印结果 | 约 40 分钟 |
| 一张 Excel 表 | [Excel 分类导出 CSV](../practice/workbook-to-csv.md) | 约 20 分钟 |
| 一块单片机 | [让外接 LED 闪起来](../practice/microcontroller-blink.md) | 约 8 分钟 |
| 一道竞赛题 | [竞赛七题](../practice/contest.md) | 按题挑，单题 15–30 分钟 |
| 说不清，只想先看看 | [15 分钟速览](../tour.md) | 15 分钟 |

用到陌生写法时，回看[语言指南](../language/index.md)和[标准库指南](../stdlib/index.md)。查合同或函数签名时，使用[语言参考](../reference/language/index.md)和[标准库 API](../stdlib/api/index.md)。

## 这台设备上的进度

页面按“读过”记录，不上传、不联网。它不是成绩单：勾掉一页只说明你看过，不说明你写得出；真正算数的，是每页检查点里那些不看教程也能做到的事。

<div class="el-progress" data-el-progress hidden>
<div class="el-progress__head">
<p class="el-progress__count"><span data-el-progress-count>0</span><small data-el-progress-total> / 0 页</small></p>
<p class="el-progress__label">读过的页面会记在这台设备上</p>
</div>
<div class="el-progress__track"><div class="el-progress__fill" data-el-progress-fill></div></div>
<p class="el-progress__resume" data-el-progress-resume hidden></p>
<button class="el-progress__reset" type="button" data-el-progress-reset>清空本机进度</button>
</div>
