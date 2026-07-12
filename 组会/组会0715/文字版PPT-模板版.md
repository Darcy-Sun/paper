# 组会0715文字版PPT（模板版）

说明：该版本直接基于 `组会/组会0205/组会-0205.pptx` 的 16 页模板替换文字和图片。

## Slide 1: 面向 COTS 上星的编译器级软错误防护与辐射实验验证

**页面文字：**
- 标题：面向 COTS 上星的编译器级软错误防护与辐射实验验证
- 副标题：从 ASTRAEUS 项目到 ASPIS 编译器级 SIHFT
- 文献一：Software Techniques for Soft Error Resilience: the ASTRAEUS project
- 文献二：Laser and Radiation Testing of Compiler-Based Protection for Multi-Bit Upsets
- 2026年7月15日

**原文图表：**
- 无

## Slide 2: 选题边界：航天基本盘 + 编译器级容错

**页面文字：**
- 标题：选题边界：航天基本盘 + 编译器级容错
- 副标题：不讲普通卫星调度，不讲普通数据中心容错
- 两篇文章都必须面向航天、辐射环境或 COTS 上星
- 方向靠近 EXPERTISE：软件冗余、编译器插桩、软错误检测
- CONDA 只作为技术味道参照，不作为本次入选论文
- 本次主线：COTS 高性能计算如何通过 SIHFT 获得结果可信性

**原文图表：**
- 无

## Slide 3: 背景：COTS 上星的性能与可靠性矛盾

**页面文字：**
- 标题：背景：COTS 上星的性能与可靠性矛盾
- 副标题：Rad-hard 可靠但慢且贵，COTS 快但不耐辐射
- 太空超算需要更强星上处理能力：通信载荷、遥感处理、在轨智能计算
- 传统抗辐射器件可靠，但成本高、供货周期长、算力有限
- COTS 器件性能高、成本低、生态成熟，但缺少空间辐射可靠性
- 核心问题：能不能用软件/编译器级容错补齐 COTS 可靠性短板？

**原文图表：**
- 无

## Slide 4: 一、Software Techniques for Soft Error Resilience: the ASTRAEUS project

**页面文字：**
- 标题：一、Software Techniques for Soft Error Resilience: the ASTRAEUS project
- 副标题：航天项目路线图：COTS in space + SIHFT
- 会议：Euromicro DSD 2025
- 作者：Politecnico di Milano + Argotec
- 背景：ESA ARTES/ASTRAEUS 项目
- 定位：说明 COTS 上星为什么需要软件级辐射缓解

**原文图表：**
- 无

## Slide 5: ASTRAEUS 的目标：降低 COTS 上星风险

**页面文字：**
- 标题：ASTRAEUS 的目标：降低 COTS 上星风险
- 副标题：软件缓解为主，结合必要硬件缓解
- 目标：提升 COTS 器件在空间通信应用中的可用性
- 方法：开发硬件和软件辐射缓解技术，尤其关注软件侧
- 技术路线：通过编译工具链改造识别瞬态故障并触发容错措施
- 预期：降低软件级辐射缓解技术风险，推动高性能低成本 COTS 上星

**原文图表：**
- 无

## Slide 6: 应用场景：数字再生星载处理器

**页面文字：**
- 标题：应用场景：数字再生星载处理器
- 副标题：原文 Fig. 1 + Fig. 2
- 系统场景：卫星通信载荷 OBP
- 技术基础：SDR 软件定义无线电
- 处理链路：A/D、解复用、解调、解码、数据处理、编码、调制、D/A
- 评估指标：BER / FER，用于衡量通信链路输出正确性

**原文图表：**
- Paper 1 Fig. 1 General Architecture
- Paper 1 Fig. 2 Demonstrator Block Diagram

## Slide 7: 功能块：真实载荷中的多路处理链

**页面文字：**
- 标题：功能块：真实载荷中的多路处理链
- 副标题：原文 Fig. 3
- Channel Demultiplexer 后形成多路并行接收链
- 每条链包含 SRRC、AGC、Timing Recovery、Costas、Decoder 等模块
- 这些模块共同构成 SDR-based regenerative processor
- 说明软件容错对象不只是单个函数，而是复杂载荷处理流水线

**原文图表：**
- Paper 1 Fig. 3 Overall system: functional block diagram

## Slide 8: ASTRAEUS 的验证路径

**页面文字：**
- 标题：ASTRAEUS 的验证路径
- 副标题：原文 Section VI Verification Plan
- 功能验证：确认测试应用、FPGA 电路和集成逻辑正确
- 缓解方案验证：确认 SIHFT 插桩没有引入新 bug
- 性能评估：执行时间、WCET、内存占用、目标文件大小
- 可靠性验证：软件/硬件故障注入、激光注入、Californium、质子测试

**原文图表：**
- Paper 1 Section VI Verification Plan

## Slide 9: 二、Laser and Radiation Testing of Compiler-Based Protection for Multi-Bit Upsets

**页面文字：**
- 标题：二、Laser and Radiation Testing of Compiler-Based Protection for Multi-Bit Upsets
- 副标题：从项目路线进入具体工具 ASPIS 的真实辐射验证
- 会议：IEEE ICCD 2025
- 对象：ASPIS 编译器级 SIHFT 工具
- 平台：STM32 + FreeRTOS
- 实验：ESA ESTEC 激光故障注入 + Californium-252 辐射测试

**原文图表：**
- 无

## Slide 10: ASPIS：LLVM IR 层自动插入保护

**页面文字：**
- 标题：ASPIS：LLVM IR 层自动插入保护
- 副标题：原文 Fig. 1
- Frontend 将源代码转为 LLVM IR
- ASPIS 在 IR 层插入 Data Protection 和 CFG Protection
- 数据保护基于 EDDI/sEDDI：复制指令与数据并做一致性检查
- 控制流保护基于 RASM/CFCSS：检测非法控制流跳转

**原文图表：**
- Paper 2 Fig. 1 The ASPIS compilation pipeline

## Slide 11: EDDI 原理：一份计算 + 一份副本 + 一致性检查

**页面文字：**
- 标题：EDDI 原理：一份计算 + 一份副本 + 一致性检查
- 副标题：原文 Section II-A
- 原始计算：a = x + y
- 副本计算：a_dup = x_dup + y_dup
- 一致性检查：check(a == a_dup)
- 目标：把静默数据损坏 SDC 转化为可检测错误

**原文图表：**
- Paper 2 Section II-A ASPIS / EDDI description

## Slide 12: 真实辐射暴露的新问题：多单元翻转与内存布局

**页面文字：**
- 标题：真实辐射暴露的新问题：多单元翻转与内存布局
- 副标题：原文 Fig. 2：AlternatedMemMap vs SequentialMemMap
- 过去很多工具默认一次事件只造成单比特翻转
- 真实激光和辐射实验发现：多数 SEE 表现为 MBU/MCU
- AlternatedMemMap 中原始变量和副本相邻，可能一起翻转并漏检
- SequentialMemMap 拉开原始与副本距离，但效果受寄存器 spill 影响

**原文图表：**
- Paper 2 Fig. 2 AlternatedMemMap vs SequentialMemMap
- Paper 2 Section III-A/B

## Slide 13: 检测之后如何恢复：FreeRTOS 混合关键性重执行

**页面文字：**
- 标题：检测之后如何恢复：FreeRTOS 混合关键性重执行
- 副标题：原文 Fig. 3
- ASPIS 本身负责检测，不内置完整恢复机制
- 作者修改 FreeRTOS 调度器，引入混合关键性模式
- 高关键任务出错：重执行以保证正确输出
- 低关键任务出错：直接丢弃，保障关键任务截止期

**原文图表：**
- Paper 2 Fig. 3 Mixed-criticality re-execution

## Slide 14: 实验结果：激光注入下 SDC 显著下降

**页面文字：**
- 标题：实验结果：激光注入下 SDC 显著下降
- 副标题：原文 Table I + Fig. 4
- 测试对象：SHA、MM、Latnav、FreeRTOS
- FreeRTOS 未保护：SDC 0.635%
- FreeRTOS + SequentialMemMap + Recovery：SDC 0.016%
- 有效故障下 SDC 从 28.72% 降到 0.47%，保护提升超过 61×

**原文图表：**
- Paper 2 Table I
- Paper 2 Fig. 4

## Slide 15: 实验结果：Californium 辐射与 MWTF 提升

**页面文字：**
- 标题：实验结果：Californium 辐射与 MWTF 提升
- 副标题：原文 Fig. 5 + Table II/III
- 252Cf 测试：更接近封装杂质产生的 alpha 辐射环境
- MM：SDC 0.08%；FreeRTOS：SDC 0.11%
- MM 基准上 ASPIS 使 MWTF 最高提升 14.91×
- 结论：真实辐射下 ASPIS 仍具备有效检测能力

**原文图表：**
- Paper 2 Fig. 5
- Paper 2 Table II
- Paper 2 Table III

## Slide 16: 总结：太空超算容错需要进入编译器与运行时

**页面文字：**
- 标题：总结：太空超算容错需要进入编译器与运行时
- 副标题：两篇文章分别给出工程路线和实验验证
- ASTRAEUS：说明 COTS 上星为什么需要 SIHFT 和逐级辐射验证
- ASPIS：证明编译器级保护在激光/辐射实验下可以显著降低 SDC
- 关键启示：真实辐射会暴露 MBU/MCU、内存布局和恢复调度问题
- 对应综述：软件定义容错不能只停留在容器重启，还要深入编译器、内存布局和 RTOS 调度

**原文图表：**
- 无
