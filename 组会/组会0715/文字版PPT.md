# 组会0715文字版PPT

说明：本文件对应 `组会-0715.pptx`，逐页列出页面文字和使用的原文图表。

## Slide 1: 封面

**页面文字：**

- 面向 COTS 上星的编译器级软错误防护与辐射实验验证
- 从 ASTRAEUS 项目到 ASPIS 编译器级 SIHFT

**使用图表：**
- 无

## Slide 2: 选题边界

**页面文字：**

- 航天/辐射/COTS 上星是硬条件
- 方向靠近 0205 EXPERTISE 的软件/编译器层容错
- CONDA 只作为方向参照，不入选

**使用图表：**
- 无

## Slide 3: COTS 上星矛盾

**页面文字：**

- Rad-hard 可靠但昂贵且性能有限
- COTS 高性能、低成本、生态成熟，但不耐辐射
- 核心问题：用软件/编译器级容错补足可靠性

**使用图表：**
- Paper 1: Abstract, Section I, Section V

## Slide 4: 第一篇章节页

**页面文字：**

- 第一篇：Software Techniques for Soft Error Resilience: the ASTRAEUS project
- 定位：航天项目路线图

**使用图表：**
- 无

## Slide 5: ASTRAEUS 项目目标

**页面文字：**

- 目标：提升 COTS 在空间通信应用中的可用性
- 重点：软件实现硬件容错 SIHFT
- 输出：改进 ASPIS 并进行故障注入/辐射验证

**使用图表：**
- Paper 1: Abstract, Section I, Section VII

## Slide 6: ASTRAEUS 应用场景

**页面文字：**

- 系统场景：卫星通信载荷 OBP
- 技术基础：SDR
- 处理链路：信道化、解调、LDPC 编解码、帧格式化

**使用图表：**
- Paper 1 Fig. 1
- Paper 1 Fig. 2

## Slide 7: ASTRAEUS 功能块

**页面文字：**

- 多路并行接收链
- 包括 SRRC、AGC、Timing Recovery、Costas、Decoder
- 用例贴近通信载荷核心处理链

**使用图表：**
- Paper 1 Fig. 3

## Slide 8: ASTRAEUS 验证路径

**页面文字：**

- 功能验证 -> 缓解方案验证 -> 性能评估 -> 理论可靠性
- 软件/硬件故障注入 -> 激光注入 -> Californium -> 质子测试

**使用图表：**
- Paper 1 Section VI

## Slide 9: 第二篇章节页

**页面文字：**

- 第二篇：Laser and Radiation Testing of Compiler-Based Protection for Multi-Bit Upsets
- 定位：编译器级 SIHFT 的真实辐射实验验证

**使用图表：**
- 无

## Slide 10: ASPIS 编译流程

**页面文字：**

- LLVM IR 层插入 Data Protection 和 CFG Protection
- 数据保护采用 EDDI/sEDDI
- 控制流保护采用 RASM/CFCSS

**使用图表：**
- Paper 2 Fig. 1

## Slide 11: EDDI 原理

**页面文字：**

- 原始计算与副本计算同时存在
- 通过一致性检查发现软错误
- 目标是降低 SDC

**使用图表：**
- Paper 2 Section II-A

## Slide 12: 多单元翻转与内存布局

**页面文字：**

- AlternatedMemMap 会让原始变量和副本相邻
- MCU 可能同时破坏原始/副本，导致漏检
- SequentialMemMap 拉开两份数据距离

**使用图表：**
- Paper 2 Fig. 2

## Slide 13: FreeRTOS 恢复机制

**页面文字：**

- ASPIS 检测错误
- FreeRTOS 切换高关键性模式
- 高关键任务重执行，低关键任务丢弃

**使用图表：**
- Paper 2 Fig. 3

## Slide 14: 激光实验结果

**页面文字：**

- FreeRTOS 未保护 SDC 0.635%
- Seq. + Recovery 后 SDC 0.016%
- 有效故障下 SDC 从 28.72% 降到 0.47%

**使用图表：**
- Paper 2 Table I
- Paper 2 Fig. 4

## Slide 15: Californium 与 MWTF

**页面文字：**

- 252Cf 测试中 MM SDC 0.08%，FreeRTOS SDC 0.11%
- MM 基准 MWTF 最高提升 14.91×
- 真实辐射下 ASPIS 仍有效

**使用图表：**
- Paper 2 Fig. 5
- Paper 2 Table II
- Paper 2 Table III

## Slide 16: 总结

**页面文字：**

- ASTRAEUS 给出 COTS 上星和 SIHFT 工程路线
- ASPIS 用真实辐射实验验证编译器级保护
- 太空超算容错需要进入编译器、内存布局、RTOS 调度

**使用图表：**
- 无
