# 执行策略与计算设备

执行策略为一次计算列出可选的执行方式。每个候选先核对本次函数、输入和执行环境，再决定能否承担这次计算。对同一任务，可以优先使用本机设备，也可以显式加入个人 Runtime 会话提供的同账户授权设备。

| 要做什么 | 入口 | 当前源码范围 |
| --- | --- | --- |
| 批量逐元素计算 | `batch(policy:)` | 支持普通执行。采用默认无序合同、没有索引绑定的单一数组变化域还可借调设备，结果按主域顺序返回。 |
| 为既有数组映射选后端 | 数组 `map(policy:)` | 现存迁移期重载，可按实际准入选择普通 CPU、原生 CPU 内核、SIMD、工作池、本机 GPU 或借调设备。 |
| 把张量留在本机 GPU 上做多步计算 | `TensorDevice` | 会话管理驻留缓冲，上传和回读是显式边界。用法见[性能与底层优化](../../language/performance.md)。 |
| 直接分发可移植计划 | `runPortableCompute` | 接收已编码的受检计划、按值输入行和每行输入数，支持多输入、结构化分支和定次循环。 |

## 候选顺序与自动选择

执行库从 `el:execution/index.el` 导出候选与组合函数。使用 `ordered(@[simd, normal])` 时，调用入口按列表尝试，首个准入候选执行。使用 `autoAmong` 时，在显式列出的准入候选中比较估算成本，成本相同时保留列表顺序。内置 `auto` 的候选集合为 `gpu`、`simd`、`parallel`、`native` 和 `normal`。每个调用入口有自己的支持范围。

`normal` 是普通执行候选，`native` 使用原生 CPU 内核，`simd` 要求实际发出向量算术，`parallel` 使用工作池，`gpu` 要求实际硬件和可用的设备计划。当前数组加速重载要求受检的原始整数运算及标准动态数组。普通 `Number` 或源码 `DitFloat` 可用普通候选。批量逐元素的规范入口是 `batch`，普通 `map` 保持顺序遍历。

数组 SIMD 路径当前面向 x64，非空输入至少有一对元素。回调以一个有显式类型的原始标量为输入，返回同一名义类型，且能导出无捕获的单一受检表达式。奇数长度的末尾由协调者执行原回调。

创建和组合策略只保存候选。调用时逐项准入，候选全部被拒时，`ExecutionNoViablePlan` 保留拒绝原因。若希望设备不可用时继续在普通 CPU 上运行，可把 `normal` 显式列入策略。成本估算用于选择，实际收益还取决于输入量、传输、排队和启动开销。

## 借调个人 Runtime 的设备

用会话提供的 `PersonalComputeEndpoint` 调用 `borrowedDevices(endpoint, devices: 2)`，得到最多借用两台设备的候选。缺省上限为一台。把它放进 `ordered(@[borrowedDevices(endpoint, devices: 2), normal])` 时，符合条件的 `batch` 先尝试借调，设备在提交前不可用时可走普通候选。现有数组重载还可将借调与 GPU、SIMD 或工作池放入同一个 `autoAmong` 列表。内置 `auto` 只选择本机候选。

数组借调当前要求输入和输出为同一原始无符号 32 位整数类型，并能导出单输入受检计划。端点只向同一账户当前授权的设备询价，先传计划摘要与规模估计。候选选中后才传受检计划和按值输入。接收端独立校验，在隔离工作进程中执行。全部分片成功后，调用方按输入顺序收到结果。

发出首个开工请求即提交。回执丢失时沿原租约查态，提交后的执行故障沿原调用报告。准备阶段明确报告设备不可用时，可继续尝试策略中已列出的候选。权限、编解码和运行错误各走自己的错误通道。

!!! note "实现状态"
    本节依据 EL 开发版源码。标准库已有策略、分片调度、受检计划与接收服务。完整的跨设备运行还依赖 Runtime 宿主接入授权设备目录、能力公告、设备密钥、设置界面和隔离工作进程。设备接收计算由本机供给设置和当前资源状况决定。平台支持与性能以对应宿主的实测为准。

## 核对依据

- [统一执行合同](https://github.com/steve02081504/el/blob/master/docs/spec/unified-execution.md)和 [`batch` 合同](https://github.com/steve02081504/el/blob/master/docs/spec/batch.md)规定候选准入、提交与发布。
- [个人 Runtime 规范](https://github.com/steve02081504/el/blob/master/docs/spec/personal-agent-runtime.md)说明账户和会话边界。[算力借调设计](https://github.com/steve02081504/el/blob/master/docs/design/personal-compute-offload.md)记录设备供给和租约机制，公开源码分支的设计页可能早于这里描述的接口。
