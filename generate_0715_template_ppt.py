from pathlib import Path

from pptx import Presentation
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor
from pptx.util import Inches, Pt


ROOT = Path(__file__).resolve().parent
BASE = ROOT / "组会" / "组会0715"
ASSETS = BASE / "ppt_assets" / "crops"
TEMPLATE = ROOT / "组会" / "组会0205" / "组会-0205.pptx"
OUT = BASE / "组会-0715-模板版.pptx"
MD = BASE / "文字版PPT-模板版.md"
CHECK = BASE / "内容深度与相似度核查.md"
SCRIPT = BASE / "演讲稿.md"


DARK = RGBColor(30, 40, 55)
BLUE = RGBColor(26, 84, 150)
RED = RGBColor(190, 45, 45)
GRAY = RGBColor(95, 100, 110)


def remove_shape(shape):
    el = shape._element
    el.getparent().remove(el)


def clear_slide(slide):
    for shape in list(slide.shapes):
        if shape.shape_type == 13:
            remove_shape(shape)
        elif hasattr(shape, "text_frame"):
            shape.text_frame.clear()


def textbox(slide, x, y, w, h, text, size=18, bold=False, color=DARK, align=PP_ALIGN.LEFT):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.clear()
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.name = "Microsoft YaHei"
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    return box


def bullets(slide, x, y, w, h, items, size=18):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.clear()
    tf.word_wrap = True
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = item
        p.level = 0
        p.font.name = "Microsoft YaHei"
        p.font.size = Pt(size)
        p.font.color.rgb = DARK
        p.space_after = Pt(5)
    return box


def pic(slide, name, x, y, w, h):
    path = ASSETS / name
    p = slide.shapes.add_picture(str(path), Inches(x), Inches(y), width=Inches(w))
    if p.height > Inches(h):
        scale = Inches(h) / p.height
        p.width = int(p.width * scale)
        p.height = int(p.height * scale)
    p.left = Inches(x) + int((Inches(w) - p.width) / 2)
    p.top = Inches(y) + int((Inches(h) - p.height) / 2)
    return p


def title(slide, text, sub=None):
    textbox(slide, 0.65, 0.42, 11.8, 0.55, text, 25, True, DARK)
    if sub:
        textbox(slide, 0.70, 0.98, 10.5, 0.28, sub, 11, False, GRAY)


slides = [
    {
        "title": "面向 COTS 上星的编译器级软错误防护与辐射实验验证",
        "subtitle": "从 ASTRAEUS 项目到 ASPIS 编译器级 SIHFT",
        "kind": "cover",
        "body": ["文献一：Software Techniques for Soft Error Resilience: the ASTRAEUS project",
                 "文献二：Laser and Radiation Testing of Compiler-Based Protection for Multi-Bit Upsets",
                 "2026年7月15日"],
        "figures": [],
        "script": "各位老师、同学大家好。今天汇报的主题是面向 COTS 上星的编译器级软错误防护与辐射实验验证。两篇文章都和航天、辐射环境、COTS 上星相关，同时技术方向都靠近 0205 讲过的 EXPERTISE，也就是通过软件或编译器机制提升系统对硬件软错误的检测与恢复能力。第一篇 ASTRAEUS 主要讲工程路线，第二篇 ASPIS 辐射实验主要讲具体技术验证。"
    },
    {
        "title": "选题边界：航天基本盘 + 编译器级容错",
        "subtitle": "不讲普通卫星调度，不讲普通数据中心容错",
        "body": ["两篇文章都必须面向航天、辐射环境或 COTS 上星",
                 "方向靠近 EXPERTISE：软件冗余、编译器插桩、软错误检测",
                 "CONDA 只作为技术味道参照，不作为本次入选论文",
                 "本次主线：COTS 高性能计算如何通过 SIHFT 获得结果可信性"],
        "figures": [],
        "script": "先说明选题边界。前面我提到过 CONDA，因为它和 EXPERTISE 一样属于软件和编译器层面的软错误检测，但它不是航天论文，所以不能作为这次汇报的主论文。这次的硬条件是两篇都要有航天或辐射环境基本盘，同时又要保留软件级容错的技术深度。因此我选择 ASTRAEUS 和 ASPIS 辐射测试这一组。"
    },
    {
        "title": "背景：COTS 上星的性能与可靠性矛盾",
        "subtitle": "Rad-hard 可靠但慢且贵，COTS 快但不耐辐射",
        "body": ["太空超算需要更强星上处理能力：通信载荷、遥感处理、在轨智能计算",
                 "传统抗辐射器件可靠，但成本高、供货周期长、算力有限",
                 "COTS 器件性能高、成本低、生态成熟，但缺少空间辐射可靠性",
                 "核心问题：能不能用软件/编译器级容错补齐 COTS 可靠性短板？"],
        "figures": [],
        "script": "这两篇文章的共同背景是 COTS 上星。太空超算需要更多算力，传统抗辐射器件虽然可靠，但性能、成本和供货周期都受限制。COTS 器件有很高的性能和成熟的软件生态，但它不是为辐射环境设计的，容易受到单粒子翻转等软错误影响。所以问题就变成：能不能用软件机制给 COTS 补可靠性。"
    },
    {
        "title": "一、Software Techniques for Soft Error Resilience: the ASTRAEUS project",
        "subtitle": "航天项目路线图：COTS in space + SIHFT",
        "body": ["会议：Euromicro DSD 2025",
                 "作者：Politecnico di Milano + Argotec",
                 "背景：ESA ARTES/ASTRAEUS 项目",
                 "定位：说明 COTS 上星为什么需要软件级辐射缓解"],
        "figures": [],
        "script": "第一篇是 ASTRAEUS project。它不是单点算法论文，更像 ESA 资助项目的路线图。它要回答的是：如何让 COTS SoC 用在空间通信载荷处理单元中。论文的重点不是某一个具体数据结构，而是把 SIHFT、CPU+FPGA SoC、故障注入和辐射测试放到同一个航天工程验证流程里。"
    },
    {
        "title": "ASTRAEUS 的目标：降低 COTS 上星风险",
        "subtitle": "软件缓解为主，结合必要硬件缓解",
        "body": ["目标：提升 COTS 器件在空间通信应用中的可用性",
                 "方法：开发硬件和软件辐射缓解技术，尤其关注软件侧",
                 "技术路线：通过编译工具链改造识别瞬态故障并触发容错措施",
                 "预期：降低软件级辐射缓解技术风险，推动高性能低成本 COTS 上星"],
        "figures": [],
        "script": "ASTRAEUS 的目标很直接：降低 COTS 在空间通信应用中的使用风险。COTS 的优势是性能和成本，但辐射可靠性不足。项目希望通过软件缓解为主、少量硬件缓解为辅的方式，让这些器件未来能进入通信载荷处理单元。这里和我的综述也能接上：太空超算如果要采用 COTS 或云原生运行单元，就必须补充软件定义容错机制。"
    },
    {
        "title": "应用场景：数字再生星载处理器",
        "subtitle": "原文 Fig. 1 + Fig. 2",
        "body": ["系统场景：卫星通信载荷 OBP",
                 "技术基础：SDR 软件定义无线电",
                 "处理链路：A/D、解复用、解调、解码、数据处理、编码、调制、D/A",
                 "评估指标：BER / FER，用于衡量通信链路输出正确性"],
        "figures": ["Paper 1 Fig. 1 General Architecture", "Paper 1 Fig. 2 Demonstrator Block Diagram"],
        "pics": [("astraeus_fig1_general_arch.png", 6.7, 1.05, 5.3, 2.1), ("astraeus_fig2_demonstrator.png", 6.7, 3.55, 5.3, 2.0)],
        "script": "这里是论文中的 Fig.1 和 Fig.2。它的目标应用是数字再生星载处理器，也就是通信载荷里面的核心处理链路。输入信号经过 A/D 转换、信道解复用、解调、解码、数据处理，再重新编码、调制并输出。这个场景不是普通 benchmark，它是真实卫星通信系统里的高吞吐计算链路，因此非常需要 COTS 的算力。"
    },
    {
        "title": "功能块：真实载荷中的多路处理链",
        "subtitle": "原文 Fig. 3",
        "body": ["Channel Demultiplexer 后形成多路并行接收链",
                 "每条链包含 SRRC、AGC、Timing Recovery、Costas、Decoder 等模块",
                 "这些模块共同构成 SDR-based regenerative processor",
                 "说明软件容错对象不只是单个函数，而是复杂载荷处理流水线"],
        "figures": ["Paper 1 Fig. 3 Overall system: functional block diagram"],
        "pics": [("astraeus_fig3_functional.png", 5.9, 1.0, 6.1, 4.55)],
        "script": "Fig.3 展示了更细的功能块。Channel Demultiplexer 后面是多路并行接收链，每条链包含 SRRC、AGC、Timing Recovery、Costas 和 Decoder。这个图的意义在于说明 ASTRAEUS 面对的不是单一小程序，而是通信载荷中有状态、有并行、有实时性的复杂计算链路。软件容错必须能嵌入这种处理链。"
    },
    {
        "title": "ASTRAEUS 的验证路径",
        "subtitle": "原文 Section VI Verification Plan",
        "body": ["功能验证：确认测试应用、FPGA 电路和集成逻辑正确",
                 "缓解方案验证：确认 SIHFT 插桩没有引入新 bug",
                 "性能评估：执行时间、WCET、内存占用、目标文件大小",
                 "可靠性验证：软件/硬件故障注入、激光注入、Californium、质子测试"],
        "figures": ["Paper 1 Section VI Verification Plan"],
        "script": "ASTRAEUS 的验证计划分层很清楚。第一步是功能验证，第二步是确认缓解方案本身没有引入 bug，第三步测性能开销，第四步做理论可靠性分析。之后逐步进入软件故障注入、硬件故障注入、激光故障注入、Californium 初步辐射测试和质子测试。它强调的是：软件容错不能只靠软件仿真，必须逐步接近真实辐射环境。"
    },
    {
        "title": "二、Laser and Radiation Testing of Compiler-Based Protection for Multi-Bit Upsets",
        "subtitle": "从项目路线进入具体工具 ASPIS 的真实辐射验证",
        "body": ["会议：IEEE ICCD 2025",
                 "对象：ASPIS 编译器级 SIHFT 工具",
                 "平台：STM32 + FreeRTOS",
                 "实验：ESA ESTEC 激光故障注入 + Californium-252 辐射测试"],
        "figures": [],
        "script": "第二篇论文进入具体技术验证。它选取 ASPIS 这个 LLVM 编译器级 SIHFT 工具，在 STM32 和 FreeRTOS 上做实验，并且不是只做软件注入，而是在 ESA ESTEC 进行了激光故障注入和 Californium-252 辐射测试。它回答的是：编译器级软件保护在真实辐射条件下到底有没有用。"
    },
    {
        "title": "ASPIS：LLVM IR 层自动插入保护",
        "subtitle": "原文 Fig. 1",
        "body": ["Frontend 将源代码转为 LLVM IR",
                 "ASPIS 在 IR 层插入 Data Protection 和 CFG Protection",
                 "数据保护基于 EDDI/sEDDI：复制指令与数据并做一致性检查",
                 "控制流保护基于 RASM/CFCSS：检测非法控制流跳转"],
        "figures": ["Paper 2 Fig. 1 The ASPIS compilation pipeline"],
        "pics": [("iccd_fig1_aspis_pipeline.png", 6.9, 1.0, 4.8, 4.3)],
        "script": "ASPIS 的流程在 Fig.1。源代码先经过 LLVM 前端变成 IR，然后 ASPIS 在 IR 层插入数据保护和控制流保护，最后再交给后端生成目标文件。数据保护基于 EDDI，也就是复制关键指令和数据，并在关键点比较两份状态。控制流保护则使用 RASM 或 CFCSS 这类签名机制。它的优势是自动化，不需要开发者手工改业务代码。"
    },
    {
        "title": "EDDI 原理：一份计算 + 一份副本 + 一致性检查",
        "subtitle": "原文 Section II-A",
        "body": ["原始计算：a = x + y",
                 "副本计算：a_dup = x_dup + y_dup",
                 "一致性检查：check(a == a_dup)",
                 "目标：把静默数据损坏 SDC 转化为可检测错误"],
        "figures": ["Paper 2 Section II-A ASPIS / EDDI description"],
        "script": "EDDI 的直观原理就是一份原始计算，一份副本计算，然后比较。比如 a 等于 x 加 y，那么副本 a_dup 也用 x_dup 和 y_dup 算一遍。只要两份结果不一致，就说明可能发生了软错误。它的核心目标不是阻止所有物理 fault，而是尽量避免错误静默传播成 SDC。"
    },
    {
        "title": "真实辐射暴露的新问题：多单元翻转与内存布局",
        "subtitle": "原文 Fig. 2：AlternatedMemMap vs SequentialMemMap",
        "body": ["过去很多工具默认一次事件只造成单比特翻转",
                 "真实激光和辐射实验发现：多数 SEE 表现为 MBU/MCU",
                 "AlternatedMemMap 中原始变量和副本相邻，可能一起翻转并漏检",
                 "SequentialMemMap 拉开原始与副本距离，但效果受寄存器 spill 影响"],
        "figures": ["Paper 2 Fig. 2 AlternatedMemMap vs SequentialMemMap", "Paper 2 Section III-A/B"],
        "pics": [("iccd_fig2_memmap.png", 5.55, 1.1, 6.6, 2.65)],
        "script": "这页是第二篇论文最关键的洞察。过去很多 SIHFT 工具默认一次辐射事件只造成单比特翻转，但作者的激光和 Californium 实验发现，多数事件表现为多位或多单元翻转。Fig.2 左边是原来的 AlternatedMemMap，原始变量 a 和副本 a_dup 相邻，如果一个 MCU 同时翻转它们的相同比特，那么 a 仍然等于 a_dup，检查会通过，但其实两份都错了。作者提出 SequentialMemMap，把所有原始变量放在前面，副本放在后面，拉开距离，降低同一 MCU 同时破坏原始和副本的概率。不过它不是万能的，因为变量重排可能影响后端寄存器分配并增加 spill。"
    },
    {
        "title": "检测之后如何恢复：FreeRTOS 混合关键性重执行",
        "subtitle": "原文 Fig. 3",
        "body": ["ASPIS 本身负责检测，不内置完整恢复机制",
                 "作者修改 FreeRTOS 调度器，引入混合关键性模式",
                 "高关键任务出错：重执行以保证正确输出",
                 "低关键任务出错：直接丢弃，保障关键任务截止期"],
        "figures": ["Paper 2 Fig. 3 Mixed-criticality re-execution"],
        "pics": [("iccd_fig3_mixed_criticality.png", 5.55, 1.2, 6.3, 2.5)],
        "script": "检测不是终点。ASPIS 能检测错误，但如果系统检测到以后不能恢复，对任务关键系统还是不够。作者把 ASPIS 接入 FreeRTOS，并修改调度器引入混合关键性恢复。高关键任务如果出错，就重新实例化并重执行；低关键任务则可以丢弃。这样系统在出错时进入高关键性模式，优先保证关键任务在截止期内输出正确结果。"
    },
    {
        "title": "实验结果：激光注入下 SDC 显著下降",
        "subtitle": "原文 Table I + Fig. 4",
        "body": ["测试对象：SHA、MM、Latnav、FreeRTOS",
                 "FreeRTOS 未保护：SDC 0.635%",
                 "FreeRTOS + SequentialMemMap + Recovery：SDC 0.016%",
                 "有效故障下 SDC 从 28.72% 降到 0.47%，保护提升超过 61×"],
        "figures": ["Paper 2 Table I", "Paper 2 Fig. 4"],
        "pics": [("iccd_table1_laser.png", 0.65, 4.65, 5.5, 1.25), ("iccd_fig4_laser_faults.png", 6.45, 1.05, 5.3, 4.55)],
        "script": "实验部分先看激光注入。测试对象包括 SHA、矩阵乘法、Latnav 和 FreeRTOS。最关键的是 FreeRTOS 场景，未保护时 SDC 是 0.635%，使用 SequentialMemMap 加恢复后降到 0.016%。如果只看真正产生影响的有效故障，未检测 SDC 从 28.72% 降到 0.47%，保护能力提升超过 61 倍。这个数字说明编译器级 SIHFT 不只是理论上可行，在真实物理故障注入下也能显著降低静默错误。"
    },
    {
        "title": "实验结果：Californium 辐射与 MWTF 提升",
        "subtitle": "原文 Fig. 5 + Table II/III",
        "body": ["252Cf 测试：更接近封装杂质产生的 alpha 辐射环境",
                 "MM：SDC 0.08%；FreeRTOS：SDC 0.11%",
                 "MM 基准上 ASPIS 使 MWTF 最高提升 14.91×",
                 "结论：真实辐射下 ASPIS 仍具备有效检测能力"],
        "figures": ["Paper 2 Fig. 5", "Paper 2 Table II", "Paper 2 Table III"],
        "pics": [("iccd_fig5_californium.png", 6.55, 0.95, 4.2, 3.55), ("iccd_table2_3_californium_mwtf.png", 6.0, 4.65, 5.3, 1.35)],
        "script": "再看 Californium-252 辐射测试。这个实验更接近 COTS 封装材料中放射性杂质带来的 alpha 辐射环境。结果中，矩阵乘法 SDC 是 0.08%，FreeRTOS SDC 是 0.11%。表 III 还给出 MWTF，也就是平均无故障工作量，ASPIS 在 MM 基准上最高提升 14.91 倍。虽然还需要未来质子、中子和重离子实验继续验证，但这个结果已经说明 ASPIS 在真实辐射条件下有明显效果。"
    },
    {
        "title": "总结：太空超算容错需要进入编译器与运行时",
        "subtitle": "两篇文章分别给出工程路线和实验验证",
        "body": ["ASTRAEUS：说明 COTS 上星为什么需要 SIHFT 和逐级辐射验证",
                 "ASPIS：证明编译器级保护在激光/辐射实验下可以显著降低 SDC",
                 "关键启示：真实辐射会暴露 MBU/MCU、内存布局和恢复调度问题",
                 "对应综述：软件定义容错不能只停留在容器重启，还要深入编译器、内存布局和 RTOS 调度"],
        "figures": [],
        "script": "最后总结。ASTRAEUS 给出的是 COTS 上星的工程路线，它说明为什么未来空间通信载荷和太空超算需要 SIHFT。ASPIS 论文给出的是具体实验验证，它证明编译器级保护在真实激光和辐射测试下能显著降低 SDC。更重要的是，真实辐射暴露出多位翻转、内存布局和恢复调度这些问题。对我的综述来说，这说明软件定义容错不能只停留在容器副本、健康检查和重启层面，还必须深入到编译器、内存布局和 RTOS 调度层。我的汇报结束，谢谢大家。"
    },
]


def build_ppt():
    prs = Presentation(str(TEMPLATE))
    for idx, data in enumerate(slides):
        slide = prs.slides[idx]
        clear_slide(slide)
        if idx == 0:
            textbox(slide, 0.8, 0.95, 11.6, 0.8, data["title"], 29, True, DARK, PP_ALIGN.CENTER)
            textbox(slide, 1.5, 1.85, 10.3, 0.45, data["subtitle"], 17, False, BLUE, PP_ALIGN.CENTER)
            textbox(slide, 1.1, 3.0, 11.0, 1.55, "\n".join(data["body"][:2]), 17, False, DARK, PP_ALIGN.CENTER)
            textbox(slide, 5.1, 5.85, 3.2, 0.35, data["body"][2], 14, False, GRAY, PP_ALIGN.CENTER)
        elif idx in [3, 8]:
            textbox(slide, 0.9, 1.95, 11.3, 0.75, data["title"], 28, True, DARK, PP_ALIGN.CENTER)
            textbox(slide, 1.35, 2.88, 10.5, 0.42, data["subtitle"], 17, False, BLUE, PP_ALIGN.CENTER)
            bullets(slide, 2.25, 3.75, 8.7, 1.6, data["body"], 16)
        else:
            title(slide, data["title"], data.get("subtitle"))
            if data.get("pics"):
                bullets(slide, 0.75, 1.35, 4.9, 4.6, data["body"], 17)
                for p in data["pics"]:
                    pic(slide, *p)
            else:
                bullets(slide, 0.9, 1.55, 11.2, 4.7, data["body"], 20 if idx in [1, 2, 4, 7, 15] else 18)
        textbox(slide, 12.0, 7.0, 0.65, 0.25, f"{idx+1:02d}", 9, False, GRAY, PP_ALIGN.RIGHT)
    prs.save(OUT)


def build_md_and_script():
    md = ["# 组会0715文字版PPT（模板版）\n",
          "说明：该版本直接基于 `组会/组会0205/组会-0205.pptx` 的 16 页模板替换文字和图片。\n"]
    script = ["# 组会0715演讲稿（10-15分钟）\n",
              "说明：按 `组会-0715-模板版.pptx` 页码编写，整体约 10-15 分钟。\n"]
    for i, data in enumerate(slides, 1):
        md.append(f"## Slide {i}: {data['title']}\n")
        md.append("**页面文字：**")
        md.append(f"- 标题：{data['title']}")
        if data.get("subtitle"):
            md.append(f"- 副标题：{data['subtitle']}")
        for b in data["body"]:
            md.append(f"- {b}")
        md.append("\n**原文图表：**")
        if data.get("figures"):
            for f in data["figures"]:
                md.append(f"- {f}")
        else:
            md.append("- 无")
        md.append("")
        script.append(f"## Slide {i}: {data['title']}\n")
        script.append(data["script"])
        script.append("")
    MD.write_text("\n".join(md), encoding="utf-8")
    SCRIPT.write_text("\n".join(script), encoding="utf-8")


def build_check():
    old_slides = 16
    new_slides = len(slides)
    old_structure = "0205：封面 + 文献一 5页 + 文献二 8页 + 总结 + 结尾"
    new_structure = "0715：封面 + 边界/背景 2页 + 文献一 5页 + 文献二 7页 + 总结"
    text = f"""# 内容深度与相似度核查

## 1. 与 0205 的相似程度

- 页数：0205 为 {old_slides} 页，0715 模板版为 {new_slides} 页，页数一致。
- 结构相似：{old_structure}；{new_structure}。
- 技术主线相似：0205 第二篇 EXPERTISE 是软件级冗余/检错；0715 两篇围绕 SIHFT、EDDI、ASPIS、编译器插桩和辐射故障检测，技术口味一致。
- 呈现方式相似：都按“论文一、论文二”分开讲，不强行做很深的论文间融合。
- 图表使用相似：0205 使用论文原图解释机制和实验；0715 模板版使用 ASTRAEUS Fig.1-3、ICCD Fig.1-5、Table I-III。

## 2. 内容深度核查

当前版本不是只讲背景，包含了三层深度：

1. 工程动机：COTS 上星、rad-hard 与 COTS 的性能/成本/可靠性矛盾。
2. 机制细节：SIHFT、ASPIS、EDDI/sEDDI、RASM/CFCSS、AlternatedMemMap、SequentialMemMap、FreeRTOS 混合关键性恢复。
3. 实验数据：激光注入、Californium-252 辐射测试、SDC 降低、有效故障下 61× 保护提升、MWTF 14.91× 提升。

## 3. 相比 0205 的差异

- 0205 更偏“硬件 TMR + 软件 RMT”的横向对比。
- 0715 更偏“航天 COTS 上星 + 编译器级 SIHFT + 真实辐射实验”的纵向链条。
- 0715 的航天基本盘更强：ESA、COTS in space、on-board processor、laser/radiation testing、FreeRTOS aerospace benchmarks。

## 4. 风险与建议

- ASTRAEUS 是项目路线文，实验结果不如第二篇密集；汇报时应把它定位为“工程背景和验证路线”，不要当作算法论文讲。
- 第二篇 ICCD 是核心技术深度来源，建议讲得更细，特别是 Fig.2 内存布局和 Table I/Fig.4 实验结果。
- 如果时间不够，Slide 6 和 Slide 7 可合并；Slide 14 和 Slide 15 是结果页，不建议删。
"""
    CHECK.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    build_ppt()
    build_md_and_script()
    build_check()
    print(OUT)
    print(MD)
    print(SCRIPT)
    print(CHECK)
