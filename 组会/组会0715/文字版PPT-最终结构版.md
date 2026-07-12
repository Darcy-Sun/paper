# 组会0715文字版PPT-最终结构版

主题：**面向 COTS 上星的编译器级软错误防护与辐射实验验证**

说明：

- 结构按要求组织为：总目录 → 第一篇主题页 → 第一篇正文页 → 第二篇主题页 → 第二篇正文页 → 总结页 → 结束页。
- 正文页均配原文图/表，并标注来自哪篇论文的哪个 Figure/Table。
- 两篇文章不做强绑定，只保持同一大方向：**航天辐射环境下的软件/编译器级容错**。

---

## Slide 1 总目录

### 页面标题

面向 COTS 上星的编译器级软错误防护与辐射实验验证

### 页面文字

1. 研究背景：COTS 上星的性能与可靠性矛盾
2. 文献一：ASTRAEUS 项目  
   软件级软错误韧性的航天工程路线
3. 文献二：ASPIS 编译器级保护  
   激光与辐射环境下的实验验证
4. 总结：对太空超算软件定义容错的启示

### 配图建议

- 无需原文图，可使用简单四段目录排版。
- 如果必须放图，可在右下角小放：Paper 2 Fig. 1（ASPIS compilation pipeline）作为技术主线暗示。

---

# 第一部分：ASTRAEUS 项目

---

## Slide 2 第一篇文章主题页

### 页面标题

文献一：Software Techniques for Soft Error Resilience: the ASTRAEUS project

### 页面文字

- 会议：Euromicro DSD 2025
- 作者：Politecnico di Milano + Argotec
- 项目背景：ESA ARTES / ASTRAEUS
- 研究对象：空间通信载荷中的 COTS SoC
- 核心问题：如何通过软件级软错误韧性技术降低 COTS 上星风险？

### 配图建议

- 可用 Paper 1 Fig. 1 的简化架构图作为右侧视觉元素。
- 原文图表：**Paper 1 Fig. 1 General Architecture of a Digital Regenerative On-Board Processor**

---

## Slide 3 COTS 上星：为什么需要软件级容错？

### 页面标题

COTS 上星的矛盾：高性能与低可靠性并存

### 页面文字

- 航天任务越来越需要高性能在轨处理能力：通信载荷处理、遥感预处理、在轨智能计算。
- 传统抗辐射器件可靠性高，但通常存在成本高、供货周期长、算力有限等问题。
- COTS 器件性能高、成本低、软件生态成熟，但并非为辐射环境设计。
- ASTRAEUS 的基本思路：用软件实现硬件容错（SIHFT）补齐 COTS 的可靠性短板。

### 配图建议

- 左侧文字，右侧放 Paper 1 Fig. 1。
- 讲 COTS 上星时，用 Fig. 1 强调目标不是单一芯片，而是完整星载通信处理链。

### 原文图表

- **Paper 1 Fig. 1 General Architecture of a Digital Regenerative On-Board Processor**

---

## Slide 4 ASTRAEUS 的系统场景：星载通信载荷处理器

### 页面标题

应用场景：数字再生星载处理器

### 页面文字

- ASTRAEUS 选择卫星通信载荷中的 On-Board Processor（OBP）作为目标场景。
- 系统基于 SDR（Software Defined Radio）思想，用软件处理多种信号链路。
- 典型处理流程包括：
  - A/D 转换；
  - 信道解复用；
  - 解调与解码；
  - 数据处理；
  - 编码、调制与 D/A 输出。
- 该场景既需要高吞吐计算，又必须面对空间辐射环境。

### 配图建议

- 使用 Paper 1 Fig. 1 放大展示。
- 可以在图上用红框标出 Data Processing 模块，说明这是未来 COTS/SoC 发力的位置。

### 原文图表

- **Paper 1 Fig. 1 General Architecture of a Digital Regenerative On-Board Processor**

---

## Slide 5 Demonstrator：从架构到验证平台

### 页面标题

验证平台：面向通信载荷的 Demonstrator

### 页面文字

- ASTRAEUS 不是只讨论抽象理论，而是设计一个可验证的技术 demonstrator。
- Demonstrator 中包含：
  - Channel Demultiplexer；
  - Decoders；
  - Data Formatters；
  - Encoders。
- 这些模块对应真实通信载荷中的关键处理步骤。
- 通过该平台可以评估：软件缓解机制是否影响功能正确性、性能和可靠性。

### 配图建议

- 使用 Paper 1 Fig. 2。
- 版式：上方标题，下方大图，右侧或下方放 3 条解释。

### 原文图表

- **Paper 1 Fig. 2 Demonstrator Block Diagram**

---

## Slide 6 功能块细化：多路并行接收链

### 页面标题

功能块细化：多路并行接收链与 SDR 处理流程

### 页面文字

- Channel Demultiplexer 后形成多路并行接收链。
- 每条接收链包含：
  - SRRC；
  - AGC；
  - Timing Recovery；
  - Costas；
  - Decoder。
- 这说明软件容错对象并不是一个简单函数，而是复杂、有状态、并行的星载处理流水线。
- 对太空超算而言，软件容错需要能嵌入真实任务链路，而不是只在 toy benchmark 中有效。

### 配图建议

- 使用 Paper 1 Fig. 3。
- 可以把图放大占据页面 60%-70%，文字放右侧。

### 原文图表

- **Paper 1 Fig. 3 Overall system: functional block diagram**

---

## Slide 7 ASTRAEUS 的验证路线

### 页面标题

验证路线：从软件注入到真实辐射测试

### 页面文字

- ASTRAEUS 的验证计划分为多个层次：
  1. 测试应用和基准程序的功能验证；
  2. 缓解方案功能验证；
  3. 性能评估：执行时间、内存占用、目标文件大小；
  4. 理论可靠性评估；
  5. 软件/硬件故障注入；
  6. 激光故障注入；
  7. Californium 初步辐射测试；
  8. 质子测试。
- 关键思想：软件级容错不能只停留在仿真，需要逐步走向真实物理辐射验证。

### 配图建议

- 原文没有单独流程图，可使用 Paper 1 Fig. 3 作为左侧背景图，右侧用自制阶梯流程表示验证路线。
- 若严格只用原文图，则复用 **Paper 1 Fig. 3**，说明该验证路线服务于这个通信载荷处理链。

### 原文图表

- **Paper 1 Fig. 3 Overall system: functional block diagram（复用）**
- 文字来源：**Paper 1 Section VI Verification Plan**

---

# 第二部分：ASPIS 编译器级保护与辐射实验

---

## Slide 8 第二篇文章主题页

### 页面标题

文献二：Laser and Radiation Testing of Compiler-Based Protection for Multi-Bit Upsets

### 页面文字

- 会议：IEEE ICCD 2025
- 研究对象：ASPIS 编译器级 SIHFT 工具
- 实验平台：STM32 微控制器 + FreeRTOS
- 实验环境：ESA ESTEC
- 实验方法：激光故障注入 + Californium-252 辐射测试
- 核心问题：编译器级软件保护在真实辐射环境下是否有效？

### 配图建议

- 使用 Paper 2 Fig. 1 ASPIS compilation pipeline。

### 原文图表

- **Paper 2 Fig. 1 The ASPIS compilation pipeline**

---

## Slide 9 ASPIS：LLVM IR 层自动插入保护

### 页面标题

ASPIS：在编译器中自动注入数据流与控制流保护

### 页面文字

- ASPIS 是基于 LLVM 的编译器级 SIHFT 框架。
- 编译流程：
  - 源代码经 Frontend 转为 LLVM IR；
  - ASPIS 在 IR 层插入 Data Protection；
  - 再插入 CFG Protection；
  - 最终由 Backend 生成目标文件。
- 数据保护：基于 EDDI/sEDDI，复制指令与数据并做一致性检查。
- 控制流保护：基于 CFCSS/RASM，检测异常跳转。
- 优点：减少人工插桩，降低星载软件开发和验证负担。

### 配图建议

- 使用 Paper 2 Fig. 1。
- 图放右侧，左侧解释 Data Protection 与 CFG Protection。

### 原文图表

- **Paper 2 Fig. 1 The ASPIS compilation pipeline**

---

## Slide 10 EDDI 原理：软件级冗余检测

### 页面标题

EDDI：一份原始计算，一份副本计算

### 页面文字

- EDDI 的基本思路是复制程序状态和关键指令。
- 简化逻辑：
  - 原始计算：`a = x + y`
  - 副本计算：`a_dup = x_dup + y_dup`
  - 一致性检查：`check(a == a_dup)`
- 如果两份状态不一致，说明可能发生软错误。
- 目标：把静默数据损坏（SDC）转化为可检测错误。
- 与 0205 的 EXPERTISE 类似：都是通过软件冗余保护计算结果，只是 ASPIS 在编译器 IR 层自动完成。

### 配图建议

- 正文页需要配图，可复用 Paper 2 Fig. 1，同时在左侧自制 EDDI 简化公式。
- 如果后续做正式 PPT，可以把 Fig. 1 中 Data Protection 模块局部放大。

### 原文图表

- **Paper 2 Fig. 1 The ASPIS compilation pipeline（复用，突出 Data Protection）**
- 文字来源：**Paper 2 Section II-A ASPIS**

---

## Slide 11 真实辐射暴露的新问题：多单元翻转

### 页面标题

多单元翻转：原始数据和副本可能一起坏

### 页面文字

- 过去很多编译器级容错工具假设一次事件主要造成单比特翻转。
- 作者在激光和 Californium 实验中发现，大多数 SEE 表现为 MBU/MCU。
- 默认 AlternatedMemMap 中，原始变量和副本变量交替存放：
  - `a`
  - `a_dup`
  - `b`
  - `b_dup`
- 如果 MCU 同时翻转 `a` 和 `a_dup` 的同一位，检查仍然通过，但两份数据都错了。
- 这会导致最危险的结果：SDC。

### 配图建议

- 使用 Paper 2 Fig. 2 左侧 AlternatedMemMap 部分。
- 可在图旁标注：`a == a_dup` 但两者都错误。

### 原文图表

- **Paper 2 Fig. 2 Difference between an MCU ... with AlternatedMemMap and SequentialMemMap**

---

## Slide 12 SequentialMemMap：拉开原始变量和副本变量

### 页面标题

SequentialMemMap：通过内存布局降低漏检概率

### 页面文字

- 作者提出 SequentialMemMap：
  - 先放所有原始变量；
  - 再放所有副本变量。
- 目的：最大化原始数据和副本数据之间的距离。
- 好处：同一个 MCU 更难同时破坏一对原始/副本。
- 局限：
  - 变量重排会影响寄存器分配；
  - 可能增加 spill；
  - 对不同程序效果不同。
- 结论：软件容错不能只看算法，还要考虑编译器后端和硬件存储布局。

### 配图建议

- 使用 Paper 2 Fig. 2 右侧 SequentialMemMap 部分。
- 也可以整张 Fig. 2 放大，对比左侧和右侧。

### 原文图表

- **Paper 2 Fig. 2 Difference between an MCU ... with AlternatedMemMap and SequentialMemMap**

---

## Slide 13 FreeRTOS 恢复：检测之后如何继续运行

### 页面标题

检测不是终点：FreeRTOS 混合关键性重执行

### 页面文字

- ASPIS 原本负责检测错误，但不内置完整恢复机制。
- 作者修改 FreeRTOS 调度器，引入混合关键性恢复。
- 当 ASPIS 检测到错误：
  - 高关键任务：重执行；
  - 低关键任务：丢弃；
  - 系统切换到高关键性模式。
- 这样可以在故障发生后优先保证关键任务的正确输出和截止期。
- 对星载系统的启示：姿轨控、遥测遥控等生命线任务应获得更高恢复优先级。

### 配图建议

- 使用 Paper 2 Fig. 3。

### 原文图表

- **Paper 2 Fig. 3 Example of mixed-criticality re-execution**

---

## Slide 14 激光实验结果：SDC 显著降低

### 页面标题

激光故障注入：ASPIS 显著降低 SDC

### 页面文字

- 实验对象：
  - SHA；
  - MatMult；
  - Latnav；
  - FreeRTOS。
- FreeRTOS 场景：
  - 未保护版本：SDC = 0.635%
  - SequentialMemMap + Recovery：SDC = 0.016%
- 若只看有效故障：
  - 未保护系统 SDC 占 28.72%
  - 加保护与恢复后 SDC 占 0.47%
  - 保护能力提升超过 61 倍。

### 配图建议

- 左侧放 Paper 2 Table I（激光实验结果表）。
- 右侧放 Paper 2 Fig. 4（effective faults 柱状图）。
- 页面重点突出 FreeRTOS 那一行。

### 原文图表

- **Paper 2 Table I Laser testing outcome ratios**
- **Paper 2 Fig. 4 Percentage of different outcomes during laser experiment**

---

## Slide 15 Californium 辐射实验与 MWTF

### 页面标题

Californium 辐射测试：真实辐射下仍有效

### 页面文字

- Californium-252 测试更接近 COTS 封装杂质导致的 alpha 辐射环境。
- 测试对象：MM 与 FreeRTOS。
- 结果：
  - MM：SDC = 0.08%
  - FreeRTOS：SDC = 0.11%
- MWTF 结果：
  - MM 基准上，ASPIS 最高带来 14.91× 提升。
- 结论：编译器级 SIHFT 在真实辐射条件下仍具有有效检测能力。

### 配图建议

- 使用 Paper 2 Fig. 5（Californium 结果饼图）。
- 右下角补 Paper 2 Table II / Table III。

### 原文图表

- **Paper 2 Fig. 5 Californium percentage of outcomes**
- **Paper 2 Table II Outcome ratios of Californium testing**
- **Paper 2 Table III Mean-Work-To-Failure for MM benchmark**

---

## Slide 16 总结页

### 页面标题

总结：软件定义容错需要进入编译器与运行时

### 页面文字

- 第一篇 ASTRAEUS：
  - 给出 COTS 上星的工程动因；
  - 提出 SIHFT + 软硬结合的空间通信载荷验证路线。
- 第二篇 ASPIS：
  - 用激光和 Californium 辐射测试验证编译器级保护；
  - 发现 MBU/MCU 下内存布局会影响漏检率；
  - 将检测机制与 FreeRTOS 混合关键性恢复结合。
- 对太空超算的启示：
  - 容错不能只停留在容器重启和服务副本；
  - 还需要深入到编译器插桩、内存布局、RTOS 调度和任务关键性管理。

### 配图建议

- 可放两篇文章图的缩略图：
  - Paper 1 Fig. 3；
  - Paper 2 Fig. 2 或 Fig. 4。

### 原文图表

- 可选：**Paper 1 Fig. 3 + Paper 2 Fig. 4** 缩略图。

---

## Slide 17 结束页

### 页面标题

感谢各位老师和同学的聆听

### 页面文字

欢迎批评指正

### 配图建议

- 无需正文图。
- 可用简洁结束页，保留汇报题目和日期。

