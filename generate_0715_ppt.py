from pathlib import Path

from pptx import Presentation
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor
from pptx.util import Inches, Pt


ROOT = Path(__file__).resolve().parent
BASE = ROOT / "组会" / "组会0715"
ASSETS = BASE / "ppt_assets" / "crops"
TEMPLATE = ROOT / "组会" / "组会0205" / "组会-0205.pptx"
OUT_PPT = BASE / "组会-0715.pptx"
OUT_MD = BASE / "文字版PPT.md"


ACCENT = RGBColor(30, 86, 160)
ACCENT2 = RGBColor(196, 46, 46)
DARK = RGBColor(28, 38, 52)
MUTED = RGBColor(96, 106, 116)
LIGHT = RGBColor(245, 247, 250)
WHITE = RGBColor(255, 255, 255)


def delete_all_slides(prs: Presentation) -> None:
    sld_id_lst = prs.slides._sldIdLst
    for sld_id in list(sld_id_lst):
        r_id = sld_id.rId
        prs.part.drop_rel(r_id)
        sld_id_lst.remove(sld_id)


def add_textbox(slide, x, y, w, h, text="", font_size=18, bold=False, color=DARK,
                align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.TOP):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.vertical_anchor = valign
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.name = "Microsoft YaHei"
    run.font.size = Pt(font_size)
    run.font.bold = bold
    run.font.color.rgb = color
    return box


def add_bullets(slide, x, y, w, h, bullets, font_size=17):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.clear()
    tf.word_wrap = True
    for i, item in enumerate(bullets):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = item
        p.level = 0
        p.font.name = "Microsoft YaHei"
        p.font.size = Pt(font_size)
        p.font.color.rgb = DARK
        p.space_after = Pt(7)
    return box


def add_header(slide, title, section=None, page_no=None):
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = WHITE
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(0.22))
    bar.fill.solid()
    bar.fill.fore_color.rgb = ACCENT
    bar.line.fill.background()
    add_textbox(slide, 0.55, 0.38, 9.3, 0.55, title, 24, True, DARK)
    if section:
        tag = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(10.35), Inches(0.36), Inches(2.35), Inches(0.42))
        tag.fill.solid()
        tag.fill.fore_color.rgb = LIGHT
        tag.line.color.rgb = RGBColor(220, 226, 235)
        add_textbox(slide, 10.48, 0.43, 2.1, 0.24, section, 10, True, ACCENT, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
    if page_no is not None:
        add_textbox(slide, 12.25, 7.05, 0.65, 0.25, f"{page_no:02d}", 10, False, MUTED, PP_ALIGN.RIGHT)


def add_source(slide, text):
    add_textbox(slide, 0.58, 7.10, 10.8, 0.25, text, 8, False, MUTED)


def add_card(slide, x, y, w, h, fill=LIGHT):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill
    shape.line.color.rgb = RGBColor(222, 228, 235)
    return shape


def add_picture_fit(slide, path, x, y, w, h):
    pic = slide.shapes.add_picture(str(path), Inches(x), Inches(y), width=Inches(w))
    if pic.height > Inches(h):
        scale = Inches(h) / pic.height
        pic.width = int(pic.width * scale)
        pic.height = int(pic.height * scale)
    pic.left = Inches(x) + int((Inches(w) - pic.width) / 2)
    pic.top = Inches(y) + int((Inches(h) - pic.height) / 2)
    return pic


def add_section_slide(prs, title, subtitle):
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = RGBColor(248, 250, 253)
    add_textbox(slide, 0.75, 2.15, 11.7, 0.8, title, 34, True, DARK, PP_ALIGN.CENTER)
    add_textbox(slide, 1.55, 3.25, 10.2, 0.55, subtitle, 18, False, MUTED, PP_ALIGN.CENTER)
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(4.55), Inches(4.0), Inches(4.2), Inches(0.08))
    line.fill.solid()
    line.fill.fore_color.rgb = ACCENT
    line.line.fill.background()
    return slide


slides_md = []


def record(num, title, body, figures):
    slides_md.append(f"## Slide {num}: {title}\n")
    slides_md.append("**页面文字：**\n")
    for line in body:
        slides_md.append(f"- {line}")
    slides_md.append("\n**使用图表：**")
    if figures:
        for f in figures:
            slides_md.append(f"- {f}")
    else:
        slides_md.append("- 无")
    slides_md.append("")


def main():
    prs = Presentation(str(TEMPLATE))
    delete_all_slides(prs)

    # 1 Cover
    slide = prs.slides.add_slide(prs.slide_layouts[2])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = WHITE
    add_textbox(slide, 0.75, 0.85, 11.8, 0.65, "面向 COTS 上星的编译器级软错误防护与辐射实验验证", 30, True, DARK, PP_ALIGN.CENTER)
    add_textbox(slide, 1.65, 1.72, 10.1, 0.42, "从 ASTRAEUS 项目到 ASPIS 编译器级 SIHFT", 17, False, ACCENT, PP_ALIGN.CENTER)
    add_card(slide, 0.95, 2.55, 5.45, 2.55, RGBColor(248, 250, 253))
    add_textbox(slide, 1.25, 2.85, 4.8, 0.45, "文献一：ASTRAEUS project", 18, True, DARK)
    add_bullets(slide, 1.25, 3.38, 4.75, 1.15, ["COTS in space", "ESA/Argotec/Politecnico di Milano", "SIHFT 软件缓解路线"], 15)
    add_card(slide, 6.95, 2.55, 5.45, 2.55, RGBColor(248, 250, 253))
    add_textbox(slide, 7.25, 2.85, 4.8, 0.45, "文献二：ASPIS radiation testing", 18, True, DARK)
    add_bullets(slide, 7.25, 3.38, 4.75, 1.15, ["ICCD 2025", "Compiler-based SIHFT", "Laser + Californium 测试"], 15)
    add_textbox(slide, 0.9, 6.55, 11.7, 0.32, "组会汇报 0715", 13, False, MUTED, PP_ALIGN.CENTER)
    record(1, "封面", ["面向 COTS 上星的编译器级软错误防护与辐射实验验证", "从 ASTRAEUS 项目到 ASPIS 编译器级 SIHFT"], [])

    # 2 Boundary
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(slide, "选题边界：航天基本盘 + 软件/编译器层容错", "选题说明", 2)
    add_bullets(slide, 0.8, 1.35, 5.8, 2.8, [
        "两篇文章都必须面向航天、辐射环境或 COTS 上星",
        "方向靠近 0205 的 EXPERTISE：软件级冗余、编译器插桩、软错误检测",
        "不选普通卫星调度、DRL 卸载、Kubernetes 安全或数据中心容错",
        "本次主线：COTS 高性能计算如何通过 SIHFT 获得结果可信性"
    ], 18)
    add_card(slide, 7.0, 1.4, 5.35, 2.4)
    add_textbox(slide, 7.35, 1.78, 4.6, 0.45, "为什么不用 CONDA？", 20, True, ACCENT2)
    add_bullets(slide, 7.35, 2.42, 4.55, 1.1, ["技术味道接近：软件/编译器层软错误检测", "但不是航天论文，只能作为方向参照"], 16)
    add_source(slide, "文字来源：组会0715论文初筛.md")
    record(2, "选题边界", ["航天/辐射/COTS 上星是硬条件", "方向靠近 0205 EXPERTISE 的软件/编译器层容错", "CONDA 只作为方向参照，不入选"], ["无"])

    # 3 Background COTS
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(slide, "背景：COTS 上星的性能与可靠性矛盾", "共同背景", 3)
    add_card(slide, 0.75, 1.25, 3.6, 3.2)
    add_textbox(slide, 1.05, 1.55, 3.0, 0.38, "Rad-hard 器件", 20, True, ACCENT)
    add_bullets(slide, 1.05, 2.12, 2.85, 1.8, ["可靠性高", "成本高、供货慢", "性能相对受限"], 17)
    add_card(slide, 4.9, 1.25, 3.6, 3.2)
    add_textbox(slide, 5.2, 1.55, 3.0, 0.38, "COTS 器件", 20, True, ACCENT2)
    add_bullets(slide, 5.2, 2.12, 2.85, 1.8, ["性能高、生态好", "成本低、迭代快", "辐射可靠性不足"], 17)
    add_card(slide, 9.05, 1.25, 3.35, 3.2)
    add_textbox(slide, 9.35, 1.55, 2.7, 0.38, "核心问题", 20, True, DARK)
    add_bullets(slide, 9.35, 2.12, 2.65, 1.8, ["能否用软件补可靠性？", "能否量化保护效果？", "能否真实辐射验证？"], 17)
    add_textbox(slide, 1.0, 5.35, 11.4, 0.48, "结论：COTS 的性能优势需要 SIHFT 补齐软错误防护短板。", 22, True, DARK, PP_ALIGN.CENTER)
    add_source(slide, "Paper 1: ASTRAEUS, Abstract + Section I/V")
    record(3, "COTS 上星矛盾", ["Rad-hard 可靠但昂贵且性能有限", "COTS 高性能、低成本、生态成熟，但不耐辐射", "核心问题：用软件/编译器级容错补足可靠性"], ["Paper 1: Abstract, Section I, Section V"])

    # Section Paper 1
    add_section_slide(prs, "第一篇：ASTRAEUS 项目", "从 COTS 上星需求到软件缓解路线")
    record(4, "第一篇章节页", ["第一篇：Software Techniques for Soft Error Resilience: the ASTRAEUS project", "定位：航天项目路线图"], [])

    # 5 Paper1 Info
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(slide, "ASTRAEUS：ESA 项目层面的 SIHFT 路线", "第一篇", 5)
    add_bullets(slide, 0.75, 1.15, 5.7, 3.5, [
        "目标：推动 COTS 器件用于空间通信应用",
        "重点：硬件 + 软件辐射缓解，尤其关注软件侧",
        "合作：Politecnico di Milano + Argotec，ESA 资助",
        "预期输出：改进 ASPIS，使软件代码具备软瞬态故障识别与容忍能力"
    ], 18)
    add_card(slide, 6.95, 1.15, 5.5, 3.55)
    add_textbox(slide, 7.28, 1.48, 4.7, 0.36, "ASTRAEUS 的价值", 19, True, ACCENT)
    add_bullets(slide, 7.28, 2.05, 4.65, 1.8, ["不是单点算法，而是 COTS 上星的工程验证路线", "把 SIHFT 从学术工具推进到空间通信载荷处理器"], 17)
    add_source(slide, "Paper 1: Abstract, Section I, Section VII")
    record(5, "ASTRAEUS 项目目标", ["目标：提升 COTS 在空间通信应用中的可用性", "重点：软件实现硬件容错 SIHFT", "输出：改进 ASPIS 并进行故障注入/辐射验证"], ["Paper 1: Abstract, Section I, Section VII"])

    # 6 Use Case architecture
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(slide, "应用场景：星载多载波再生处理器", "第一篇", 6)
    add_picture_fit(slide, ASSETS/'astraeus_fig1_general_arch.png', 0.75, 1.15, 5.75, 2.05)
    add_picture_fit(slide, ASSETS/'astraeus_fig2_demonstrator.png', 0.75, 3.72, 5.75, 1.95)
    add_bullets(slide, 7.0, 1.28, 5.2, 3.6, [
        "系统场景：卫星通信载荷 OBP",
        "技术基础：SDR 软件定义无线电",
        "处理链路：信道化、解调、LDPC 编解码、帧格式化",
        "评估指标：BER / FER，体现通信链路输出正确性"
    ], 18)
    add_source(slide, "Paper 1: Fig. 1 General Architecture; Fig. 2 Demonstrator Block Diagram; Section III")
    record(6, "ASTRAEUS 应用场景", ["系统场景：卫星通信载荷 OBP", "技术基础：SDR", "处理链路：信道化、解调、LDPC 编解码、帧格式化"], ["Paper 1 Fig. 1", "Paper 1 Fig. 2"])

    # 7 Functional block
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(slide, "功能块：面向真实载荷的计算链路", "第一篇", 7)
    add_picture_fit(slide, ASSETS/'astraeus_fig3_functional.png', 0.65, 1.15, 7.0, 4.65)
    add_bullets(slide, 8.0, 1.35, 4.55, 3.4, [
        "图中链路包含多路并行接收链",
        "Demultiplexer 后进入 SRRC、AGC、Timing Recovery、Costas、Decoder",
        "该用例不是玩具程序，而是通信载荷中的核心数字处理链"
    ], 17)
    add_source(slide, "Paper 1: Fig. 3 Overall system: functional block diagram")
    record(7, "ASTRAEUS 功能块", ["多路并行接收链", "包括 SRRC、AGC、Timing Recovery、Costas、Decoder", "用例贴近通信载荷核心处理链"], ["Paper 1 Fig. 3"])

    # 8 Verification plan
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(slide, "验证路径：从功能正确到真实辐射", "第一篇", 8)
    steps = ["功能验证", "缓解方案验证", "性能评估", "理论可靠性", "软件/硬件故障注入", "激光注入", "Californium", "质子测试"]
    x = 0.65
    for i, st in enumerate(steps):
        add_card(slide, x + (i % 4)*3.1, 1.25 + (i // 4)*1.55, 2.55, 0.82, RGBColor(248, 250, 253))
        add_textbox(slide, x + (i % 4)*3.1 + 0.12, 1.47 + (i // 4)*1.55, 2.3, 0.28, f"{i+1}. {st}", 15, True, ACCENT if i < 5 else ACCENT2, PP_ALIGN.CENTER)
    add_textbox(slide, 1.0, 5.05, 11.2, 0.65, "关键思想：软件容错不能只靠仿真，需要逐步进入激光、Californium 和质子等物理实验。", 20, True, DARK, PP_ALIGN.CENTER)
    add_source(slide, "Paper 1: Section VI Verification Plan")
    record(8, "ASTRAEUS 验证路径", ["功能验证 -> 缓解方案验证 -> 性能评估 -> 理论可靠性", "软件/硬件故障注入 -> 激光注入 -> Californium -> 质子测试"], ["Paper 1 Section VI"])

    # Section Paper 2
    add_section_slide(prs, "第二篇：ASPIS 辐射实验验证", "从编译器级保护到真实 MBU/MCU 测试")
    record(9, "第二篇章节页", ["第二篇：Laser and Radiation Testing of Compiler-Based Protection for Multi-Bit Upsets", "定位：编译器级 SIHFT 的真实辐射实验验证"], [])

    # 10 ASPIS pipeline
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(slide, "ASPIS：LLVM IR 层自动插入保护", "第二篇", 10)
    add_picture_fit(slide, ASSETS/'iccd_fig1_aspis_pipeline.png', 0.75, 1.05, 5.1, 4.25)
    add_bullets(slide, 6.35, 1.25, 5.95, 3.4, [
        "数据保护：基于 EDDI/sEDDI，复制数据与关键指令并做一致性检查",
        "控制流保护：基于 RASM/CFCSS，为控制流图加入签名检查",
        "优势：在编译器 IR 层自动完成，不依赖开发者手工改业务代码"
    ], 18)
    add_source(slide, "Paper 2: Fig. 1 The ASPIS compilation pipeline; Section II-A")
    record(10, "ASPIS 编译流程", ["LLVM IR 层插入 Data Protection 和 CFG Protection", "数据保护采用 EDDI/sEDDI", "控制流保护采用 RASM/CFCSS"], ["Paper 2 Fig. 1"])

    # 11 EDDI principle
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(slide, "EDDI 原理：一份计算 + 一份副本 + 一致性检查", "第二篇", 11)
    add_card(slide, 0.95, 1.35, 5.4, 3.6, RGBColor(248, 250, 253))
    add_textbox(slide, 1.25, 1.75, 4.8, 0.4, "简化示意", 19, True, ACCENT)
    code = "a = x + y\n\na_dup = x_dup + y_dup\n\ncheck(a == a_dup)"
    add_textbox(slide, 1.35, 2.38, 4.4, 1.5, code, 24, True, DARK)
    add_bullets(slide, 7.0, 1.4, 5.0, 3.1, [
        "如果两份状态不一致，说明可能发生软错误",
        "目标不是阻止所有 fault，而是避免错误静默传播成 SDC",
        "与 0205 EXPERTISE 相似：都用软件冗余保护计算结果"
    ], 18)
    add_source(slide, "Paper 2: Section II-A ASPIS; EDDI algorithm description")
    record(11, "EDDI 原理", ["原始计算与副本计算同时存在", "通过一致性检查发现软错误", "目标是降低 SDC"], ["Paper 2 Section II-A"])

    # 12 Memory issue
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(slide, "真实辐射暴露的问题：多单元翻转会让副本一起出错", "第二篇", 12)
    add_picture_fit(slide, ASSETS/'iccd_fig2_memmap.png', 0.65, 1.0, 7.05, 2.55)
    add_bullets(slide, 8.0, 1.2, 4.55, 3.7, [
        "默认 AlternatedMemMap：原始变量和副本变量交替存放",
        "MCU 可能同时翻转 a 与 a_dup 的相同比特",
        "两份数据一起错，检查仍通过，产生 SDC",
        "SequentialMemMap：拉开原始数据与副本数据距离"
    ], 16)
    add_source(slide, "Paper 2: Fig. 2 AlternatedMemMap vs SequentialMemMap; Section III-A")
    record(12, "多单元翻转与内存布局", ["AlternatedMemMap 会让原始变量和副本相邻", "MCU 可能同时破坏原始/副本，导致漏检", "SequentialMemMap 拉开两份数据距离"], ["Paper 2 Fig. 2"])

    # 13 FreeRTOS recovery
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(slide, "检测之后：FreeRTOS 混合关键性重执行", "第二篇", 13)
    add_picture_fit(slide, ASSETS/'iccd_fig3_mixed_criticality.png', 0.7, 1.1, 5.8, 2.5)
    add_bullets(slide, 7.0, 1.05, 5.2, 3.5, [
        "ASPIS 负责检测错误，但原始工具链不内置恢复",
        "作者修改 FreeRTOS 调度器，引入混合关键性恢复",
        "高关键任务：重执行；低关键任务：丢弃",
        "意义：把错误检测和硬实时任务恢复连接起来"
    ], 17)
    add_source(slide, "Paper 2: Fig. 3 Mixed-criticality re-execution; Section III-C")
    record(13, "FreeRTOS 恢复机制", ["ASPIS 检测错误", "FreeRTOS 切换高关键性模式", "高关键任务重执行，低关键任务丢弃"], ["Paper 2 Fig. 3"])

    # 14 Experiment setting and laser results
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(slide, "实验结果一：激光故障注入显著降低 SDC", "第二篇", 14)
    add_picture_fit(slide, ASSETS/'iccd_table1_laser.png', 0.55, 1.0, 6.35, 2.4)
    add_picture_fit(slide, ASSETS/'iccd_fig4_laser_faults.png', 7.05, 1.0, 5.1, 4.3)
    add_textbox(slide, 0.85, 5.45, 11.7, 0.45, "关键数字：FreeRTOS 未保护 SDC 0.635%，Seq. + Recovery 后降至 0.016%；有效故障下 SDC 占比从 28.72% 降到 0.47%。", 17, True, ACCENT2, PP_ALIGN.CENTER)
    add_source(slide, "Paper 2: Table I Laser testing outcome ratios; Fig. 4 Laser effective faults")
    record(14, "激光实验结果", ["FreeRTOS 未保护 SDC 0.635%", "Seq. + Recovery 后 SDC 0.016%", "有效故障下 SDC 从 28.72% 降到 0.47%"], ["Paper 2 Table I", "Paper 2 Fig. 4"])

    # 15 Californium and MWTF
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(slide, "实验结果二：Californium 辐射测试与 MWTF 提升", "第二篇", 15)
    add_picture_fit(slide, ASSETS/'iccd_fig5_californium.png', 0.8, 1.0, 4.35, 3.9)
    add_picture_fit(slide, ASSETS/'iccd_table2_3_californium_mwtf.png', 5.55, 1.0, 6.2, 2.0)
    add_bullets(slide, 5.75, 3.35, 5.9, 1.55, [
        "252Cf 测试：MM SDC 0.08%，FreeRTOS SDC 0.11%",
        "MM 基准上 ASPIS 使 MWTF 最高提升 14.91×",
        "结论：真实辐射条件下，编译器级 SIHFT 仍具备有效检测能力"
    ], 16)
    add_source(slide, "Paper 2: Fig. 5 Californium results; Table II; Table III")
    record(15, "Californium 与 MWTF", ["252Cf 测试中 MM SDC 0.08%，FreeRTOS SDC 0.11%", "MM 基准 MWTF 最高提升 14.91×", "真实辐射下 ASPIS 仍有效"], ["Paper 2 Fig. 5", "Paper 2 Table II", "Paper 2 Table III"])

    # 16 Conclusion
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(slide, "总结：软件定义容错需要深入到编译器与运行时", "总结", 16)
    add_bullets(slide, 0.9, 1.25, 5.75, 3.8, [
        "第一篇 ASTRAEUS：给出 COTS 上星和 SIHFT 的工程路线",
        "第二篇 ASPIS：用真实激光/辐射实验验证编译器级保护",
        "关键启示：真实辐射会产生 MBU/MCU，软件仿真不足以覆盖",
        "面向太空超算：容错不应只停留在容器重启，还要进入编译器、内存布局、RTOS 调度"
    ], 18)
    add_card(slide, 7.05, 1.55, 5.05, 2.9)
    add_textbox(slide, 7.35, 1.95, 4.45, 0.4, "可放入综述的位置", 20, True, ACCENT)
    add_bullets(slide, 7.35, 2.55, 4.4, 1.3, ["软件定义容错机制", "运行服务层容错", "COTS + 云原生太空超算可靠性"], 17)
    add_source(slide, "总结页：结合两篇论文和当前综述结构")
    record(16, "总结", ["ASTRAEUS 给出 COTS 上星和 SIHFT 工程路线", "ASPIS 用真实辐射实验验证编译器级保护", "太空超算容错需要进入编译器、内存布局、RTOS 调度"], ["无"])

    prs.save(OUT_PPT)

    md = ["# 组会0715文字版PPT\n",
          "说明：本文件对应 `组会-0715.pptx`，逐页列出页面文字和使用的原文图表。\n"]
    md.extend(slides_md)
    OUT_MD.write_text("\n".join(md), encoding="utf-8")
    print(OUT_PPT)
    print(OUT_MD)


if __name__ == "__main__":
    main()
