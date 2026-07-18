# 组会0715文字版PPT-最终结构版

主题：**面向 COTS 上星的编译器级软错误防护与辐射实验验证**

说明：

- 这是“真正放到 PPT 页面上的文字版”，不包含讲法提示。
- 目录页、主题页、总结页、结束页不配图；正文页配原文图/表。
- 每张原文图/表只使用一次。
- 第一篇压缩讲，第二篇重点展开。

---

## Slide 1 总目录

### 页面标题

面向 COTS 上星的编译器级软错误防护与辐射实验验证

### 页面文字

1. COTS 上星与软件级容错
2. ASTRAEUS：航天场景下的 SIHFT 工程路线
3. ASPIS：编译器级保护与辐射实验验证
4. 对太空超算容错机制的启示

### 配图

无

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

### 配图

无

---

## Slide 3 COTS 上星：性能需求与可靠性缺口

### 页面标题

COTS 上星：高性能与低可靠性的矛盾

### 页面文字

- 在轨处理需求持续提升
- COTS 器件性能高、成本低、生态成熟
- 辐射环境下软错误风险更突出
- 软件级容错用于补足可靠性短板

### 配图

- 使用：`ppt_assets/crops/astraeus_fig1_general_arch.png`
- 原文图表：**Paper 1 Fig. 1 General Architecture of a Digital Regenerative On-Board Processor**

---

## Slide 4 ASTRAEUS Demonstrator：从场景到平台

### 页面标题

ASTRAEUS Demonstrator：面向通信载荷的验证平台

### 页面文字

- 目标场景：数字再生星载处理器
- 覆盖解复用、解码、格式化、编码等模块
- 面向真实通信载荷链路验证 SIHFT

### 配图

- 使用：`ppt_assets/crops/astraeus_fig2_demonstrator.png`
- 原文图表：**Paper 1 Fig. 2 Demonstrator Block Diagram**

---

## Slide 5 功能链路与验证路线

### 页面标题

软件容错需要嵌入真实任务链路

### 页面文字

- 多路并行接收链：SRRC、AGC、Timing Recovery、Costas、Decoder
- 容错对象是复杂、有状态的处理流水线
- 验证路线：故障注入、激光测试、辐射测试、质子测试

### 配图

- 使用：`ppt_assets/crops/astraeus_fig3_functional.png`
- 原文图表：**Paper 1 Fig. 3 Overall system: functional block diagram**

---

# 第二部分：ASPIS 编译器级保护与辐射实验

---

## Slide 6 第二篇文章主题页

### 页面标题

文献二：Laser and Radiation Testing of Compiler-Based Protection for Multi-Bit Upsets

### 页面文字

- 会议：IEEE ICCD 2025
- 作者：Davide Baroffio, Tomás Antonio López, Federico Reghenzani, William Fornaciari 等
- 实验背景：ESA ESTEC 激光故障注入与 Californium-252 辐射测试
- 研究对象：ASPIS 编译器级 SIHFT 工具，平台为 STM32 + FreeRTOS
- 核心问题：编译器级软件保护能否在真实物理故障环境下降低 SDC？

### 配图

无

---

## Slide 7 ASPIS：LLVM IR 层自动插入保护

### 页面标题

ASPIS：编译器级数据流与控制流保护

### 页面文字

- LLVM IR 层自动插桩
- Data Protection：EDDI / sEDDI
- CFG Protection：CFCSS / RASM
- 将软错误防护从人工代码改写转为编译器流程

### 配图

- 使用：`ppt_assets/crops/iccd_fig1_aspis_pipeline.png`
- 原文图表：**Paper 2 Fig. 1 The ASPIS compilation pipeline**

---

## Slide 8 多单元翻转与内存布局

### 页面标题

MBU / MCU：原始数据和副本可能一起出错

### 页面文字

- AlternatedMemMap：原始变量与副本变量相邻
- MCU 可能同时破坏一对原始/副本数据
- SequentialMemMap：拉开原始数据与副本数据距离
- 内存布局会影响软件冗余的漏检率

### 配图

- 使用：`ppt_assets/crops/iccd_fig2_memmap.png`
- 原文图表：**Paper 2 Fig. 2 Difference between an MCU with AlternatedMemMap and SequentialMemMap**

---

## Slide 9 FreeRTOS 混合关键性恢复

### 页面标题

检测之后：FreeRTOS 混合关键性重执行

### 页面文字

- ASPIS 负责检测，RTOS 负责恢复
- 高关键任务：重执行
- 低关键任务：丢弃
- 故障后优先保证关键任务正确完成

### 配图

- 使用：`ppt_assets/crops/iccd_fig3_mixed_criticality.png`
- 原文图表：**Paper 2 Fig. 3 Example of mixed-criticality re-execution**

---

## Slide 10 激光实验结果

### 页面标题

激光故障注入：保护配置对 SDC 的影响

### 页面文字

- 对比未保护、ASPIS、SequentialMemMap、Recovery
- FreeRTOS 未保护：SDC = 0.635%
- SequentialMemMap + Recovery：SDC = 0.016%
- 编译器保护 + 运行时恢复效果最好

### 配图

- 使用：`ppt_assets/crops/iccd_table1_laser.png`
- 原文图表：**Paper 2 Table I Laser testing outcome ratios**

---

## Slide 11 有效故障视角

### 页面标题

有效故障中：SDC 从 28.72% 降到 0.47%

### 页面文字

- 只统计真正影响执行的 effective faults
- 未保护 FreeRTOS：SDC = 28.72%
- SequentialMemMap + Recovery：SDC = 0.47%
- SDC 抑制能力提升超过 61 倍

### 配图

- 使用：`ppt_assets/crops/iccd_fig4_laser_faults.png`
- 原文图表：**Paper 2 Fig. 4 Percentage of different outcomes during laser experiment**

---

## Slide 12 Californium 辐射实验结果

### 页面标题

Californium 测试：真实辐射环境下的验证

### 页面文字

- Fig. 5 统计 effective faults 中的结果分布
- MM：有效故障中 SDC 约 0.210%
- FreeRTOS：有效故障中 SDC 约 1.551%
- 大部分有效故障被 ASPIS 检测或转化为非静默结果

### 配图

- 使用：`ppt_assets/crops/iccd_fig5_californium.png`
- 原文图表：**Paper 2 Fig. 5 Californium percentage of outcomes**

---

## Slide 13 MWTF 可靠性提升

### 页面标题

MWTF：从错误率到任务可靠性

### 页面文字

- MWTF 衡量平均完成多少工作后发生失效
- SequentialMemMap 进一步降低 SDC 风险
- MM 基准 MWTF 最高提升 14.91x
- 保护效果不仅体现在检测率，也体现在任务可靠性

### 配图

- 使用：`ppt_assets/crops/iccd_table2_3_californium_mwtf.png`
- 原文图表：**Paper 2 Table II Outcome ratios of Californium testing**；**Paper 2 Table III Mean-Work-To-Failure for MM benchmark**

---

## Slide 14 总结页

### 页面标题

总结：软件定义容错需要进入编译器与运行时

### 页面文字

- ASTRAEUS：给出 COTS 上星的 SIHFT 工程验证路线
- ASPIS：验证编译器级保护在物理故障环境下的有效性
- 关键机制：编译器插桩、内存布局、RTOS 恢复
- 对太空超算：容错需要从系统层下沉到软件栈底层

### 配图

无

---

## Slide 15 结束页

### 页面标题

感谢各位老师和同学的聆听

### 页面文字

欢迎批评指正

### 配图

无
