from pptx import Presentation
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.dml import MSO_LINE_DASH_STYLE
from pptx.dml.color import RGBColor
from pptx.util import Inches, Pt


OUT = "星载云原生论文图示方案.pptx"
FONT = "PingFang SC"

NAVY = RGBColor(31, 45, 61)
TEXT = RGBColor(45, 55, 72)
MUTED = RGBColor(102, 112, 133)
BLUE = RGBColor(55, 115, 190)
CYAN = RGBColor(38, 166, 154)
GREEN = RGBColor(95, 160, 105)
AMBER = RGBColor(224, 153, 58)
RED = RGBColor(202, 91, 87)
PURPLE = RGBColor(126, 97, 173)
LIGHT_BLUE = RGBColor(232, 241, 252)
LIGHT_CYAN = RGBColor(228, 247, 244)
LIGHT_GREEN = RGBColor(235, 247, 237)
LIGHT_AMBER = RGBColor(253, 244, 227)
LIGHT_RED = RGBColor(253, 236, 235)
LIGHT_PURPLE = RGBColor(242, 237, 249)
LIGHT_GRAY = RGBColor(246, 248, 251)
MID_GRAY = RGBColor(222, 226, 233)
WHITE = RGBColor(255, 255, 255)


def prs_new():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    return prs


def set_fill(shape, color):
    shape.fill.solid()
    shape.fill.fore_color.rgb = color


def set_line(shape, color=MID_GRAY, width=1.2):
    shape.line.color.rgb = color
    shape.line.width = Pt(width)


def add_textbox(slide, x, y, w, h, text, size=18, color=TEXT, bold=False, align=PP_ALIGN.LEFT):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.text = text
    p.alignment = align
    run = p.runs[0]
    run.font.name = FONT
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    return box


def add_title(slide, title, subtitle=None):
    add_textbox(slide, 0.55, 0.26, 8.8, 0.45, title, size=25, color=NAVY, bold=True)
    if subtitle:
        add_textbox(slide, 0.58, 0.78, 10.5, 0.32, subtitle, size=12.5, color=MUTED)
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(1.12), Inches(12.25), Inches(0.02))
    set_fill(line, MID_GRAY)
    line.line.fill.background()


def add_card(slide, x, y, w, h, title, body="", fill=LIGHT_GRAY, line=MID_GRAY,
             title_color=NAVY, body_color=TEXT, title_size=16, body_size=12.5):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    set_fill(shape, fill)
    set_line(shape, line, 1.2)
    tf = shape.text_frame
    tf.clear()
    tf.margin_left = Inches(0.15)
    tf.margin_right = Inches(0.15)
    tf.margin_top = Inches(0.10)
    tf.margin_bottom = Inches(0.08)
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.alignment = PP_ALIGN.CENTER
    r = p.runs[0]
    r.font.name = FONT
    r.font.size = Pt(title_size)
    r.font.bold = True
    r.font.color.rgb = title_color
    if body:
        p2 = tf.add_paragraph()
        p2.text = body
        p2.alignment = PP_ALIGN.CENTER
        p2.space_before = Pt(5)
        r2 = p2.runs[0]
        r2.font.name = FONT
        r2.font.size = Pt(body_size)
        r2.font.color.rgb = body_color
    return shape


def add_arrow(slide, x1, y1, x2, y2, color=MUTED, width=1.8, dashed=False):
    conn = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    conn.line.color.rgb = color
    conn.line.width = Pt(width)
    conn.line.end_arrowhead = True
    if dashed:
        conn.line.dash_style = MSO_LINE_DASH_STYLE.DASH
    return conn


def add_small_label(slide, x, y, text, color=MUTED):
    return add_textbox(slide, x, y, 2.3, 0.26, text, size=10.5, color=color, align=PP_ALIGN.CENTER)


def add_pill(slide, x, y, w, text, fill, color=NAVY):
    return add_card(slide, x, y, w, 0.42, text, "", fill=fill, line=fill, title_color=color, title_size=12.5)


def slide_cover(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    set_fill(bg, RGBColor(248, 250, 252))
    bg.line.fill.background()
    add_textbox(slide, 0.82, 1.18, 8.7, 0.7, "论文图示方案", size=34, color=NAVY, bold=True)
    add_textbox(slide, 0.86, 2.02, 10.9, 0.55, "基于云原生的太空超算软件架构设计与容错机制研究", size=20, color=TEXT)
    add_textbox(slide, 0.88, 2.72, 9.8, 0.42, "统一风格：少字、强结构、突出边界与路径", size=15, color=MUTED)
    for i, (txt, fill, col) in enumerate([
        ("任务边界", LIGHT_BLUE, BLUE),
        ("三层架构", LIGHT_CYAN, CYAN),
        ("业务链路", LIGHT_GREEN, GREEN),
        ("软件容错", LIGHT_AMBER, AMBER),
    ]):
        add_card(slide, 0.9 + i * 2.35, 4.55, 1.9, 0.75, txt, "", fill=fill, line=col, title_color=col, title_size=17)
    add_textbox(slide, 0.92, 6.55, 8.5, 0.35, "建议直接作为绘图蓝本使用，可按论文版式重绘为 draw.io / TikZ / PPT 图。", size=12.5, color=MUTED)


def slide_task_boundary(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title(slide, "图 1 任务边界与运行适配逻辑", "先筛任务，再谈运行机制；避免把地面云原生整体搬上星。")
    xs = [0.62, 3.15, 5.68, 8.21, 10.74]
    cards = [
        ("任务类型", "生命线任务\n可变任务\n协同任务", LIGHT_BLUE, BLUE),
        ("边界判定", "关键性\n可隔离性\n资源需求\n状态可恢复", LIGHT_CYAN, CYAN),
        ("可封装对象", "算法 / 模型\n任务流程\n日志分析\n协同计算", LIGHT_GREEN, GREEN),
        ("运行适配", "轻量运行时\n资源视图\n自治调度\n弱连接通信", LIGHT_AMBER, AMBER),
        ("阶段目标", "当前：窗口化上注\n未来：多星编排\n资源共享", LIGHT_PURPLE, PURPLE),
    ]
    for i, (t, b, f, c) in enumerate(cards):
        add_card(slide, xs[i], 2.15, 1.95, 2.2, t, b, fill=f, line=c, title_color=c, title_size=16, body_size=12.5)
        if i < len(cards) - 1:
            add_arrow(slide, xs[i] + 1.95, 3.25, xs[i + 1] - 0.1, 3.25, color=MUTED)
    add_card(slide, 1.35, 5.55, 10.75, 0.78, "图中精华", "星载云原生不是全量改造，而是以任务关键性和可隔离性为入口，逐步进入运行适配。", fill=WHITE, line=MID_GRAY, title_color=NAVY, title_size=14, body_size=13)


def slide_phase_targets(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title(slide, "表转图 当前阶段与未来阶段目标", "适合将阶段目标表重绘成能力演进图。")
    add_card(slide, 0.75, 1.65, 5.25, 4.65, "当前阶段", "窗口化上注\n预案化部署\n有限局部更新\n任务关键性优先\n探针检测与Daemon恢复", fill=LIGHT_BLUE, line=BLUE, title_color=BLUE, title_size=20, body_size=15)
    add_card(slide, 7.35, 1.65, 5.25, 4.65, "未来阶段", "多星服务编排\n跨节点迁移\n自治调整\n联合优化资源收益\n跨星冗余与分布式恢复", fill=LIGHT_PURPLE, line=PURPLE, title_color=PURPLE, title_size=20, body_size=15)
    add_arrow(slide, 6.05, 3.98, 7.2, 3.98, color=NAVY, width=2.2)
    add_textbox(slide, 5.65, 3.05, 2.1, 0.55, "能力成熟后扩展", size=13, color=MUTED, align=PP_ALIGN.CENTER)
    add_card(slide, 1.15, 6.55, 11.0, 0.48, "画法建议：保留表格用于精确信息；如果改成图，用左右两栏突出“当前可工程化，未来再扩展”。", fill=WHITE, line=MID_GRAY, title_color=TEXT, title_size=12.5)


def slide_architecture(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title(slide, "图 2 SAL--Platform--BA 三层架构", "三层架构的重点是隔离差异、稳定业务语义、屏蔽硬件接口。")
    add_card(slide, 0.55, 1.7, 1.95, 0.68, "地面测控", "", fill=LIGHT_GRAY, line=MID_GRAY, title_size=13)
    add_card(slide, 0.55, 2.62, 1.95, 0.68, "星间链路", "", fill=LIGHT_GRAY, line=MID_GRAY, title_size=13)
    add_card(slide, 0.55, 3.54, 1.95, 0.68, "载荷接口", "", fill=LIGHT_GRAY, line=MID_GRAY, title_size=13)
    add_card(slide, 0.55, 4.46, 1.95, 0.68, "板级设备", "", fill=LIGHT_GRAY, line=MID_GRAY, title_size=13)
    add_textbox(slide, 0.62, 1.2, 1.8, 0.3, "外部差异", size=12, color=MUTED, align=PP_ALIGN.CENTER)

    add_card(slide, 3.25, 1.25, 4.2, 1.0, "SAL 卫星适配层", "协议适配 / 链路选择 / 鉴权 / 格式归一", fill=LIGHT_CYAN, line=CYAN, title_color=CYAN, title_size=17, body_size=12.5)
    add_card(slide, 3.25, 2.75, 4.2, 1.18, "Platform 通用平台层", "遥控遥测 / 上注数传 / 任务执行 / 调度", fill=LIGHT_BLUE, line=BLUE, title_color=BLUE, title_size=17, body_size=12.5)
    add_card(slide, 3.25, 4.55, 4.2, 1.0, "BA 板级与总线抽象层", "设备访问 / 总线封装 / 状态码 / 驱动适配", fill=LIGHT_GREEN, line=GREEN, title_color=GREEN, title_size=17, body_size=12.5)

    add_card(slide, 9.1, 1.7, 3.25, 0.68, "统一命令对象", "", fill=WHITE, line=MID_GRAY, title_size=13)
    add_card(slide, 9.1, 2.62, 3.25, 0.68, "任务状态事件", "", fill=WHITE, line=MID_GRAY, title_size=13)
    add_card(slide, 9.1, 3.54, 3.25, 0.68, "遥测 / 数传数据", "", fill=WHITE, line=MID_GRAY, title_size=13)
    add_card(slide, 9.1, 4.46, 3.25, 0.68, "设备状态与异常", "", fill=WHITE, line=MID_GRAY, title_size=13)
    add_textbox(slide, 9.42, 1.2, 2.4, 0.3, "稳定软件对象", size=12, color=MUTED, align=PP_ALIGN.CENTER)

    for y in [2.04, 2.96, 3.88, 4.80]:
        add_arrow(slide, 2.55, y, 3.12, y, color=MUTED)
        add_arrow(slide, 7.55, y, 8.95, y, color=MUTED)
    add_card(slide, 1.55, 6.25, 10.2, 0.6, "图中精华：SAL吸收外部差异，Platform保持业务稳定，BA屏蔽硬件差异。", fill=WHITE, line=MID_GRAY, title_color=TEXT, title_size=13.5)


def slide_business_flows(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title(slide, "图 3 四类业务链路流转", "建议把“典型业务链路”表改画成路径图，突出三层边界。")
    add_pill(slide, 2.95, 1.18, 2.0, "SAL", LIGHT_CYAN, CYAN)
    add_pill(slide, 5.55, 1.18, 2.0, "Platform", LIGHT_BLUE, BLUE)
    add_pill(slide, 8.15, 1.18, 2.0, "BA", LIGHT_GREEN, GREEN)
    flows = [
        ("遥控", ["接入归一", "判权排队", "设备执行", "结果回传"], BLUE),
        ("遥测", ["窗口转发", "聚合告警", "状态采集", "健康信息"], GREEN),
        ("上注", ["接入", "分片校验\n版本记录", "准备回滚", ""], AMBER),
        ("数传", ["按链路下传", "缓存分片\n断点续传", "载荷数据", ""], PURPLE),
    ]
    ys = [2.0, 3.0, 4.0, 5.0]
    for idx, (name, steps, color) in enumerate(flows):
        y = ys[idx]
        add_card(slide, 0.65, y, 1.35, 0.55, name, "", fill=WHITE, line=color, title_color=color, title_size=14)
        x_positions = [3.0, 5.55, 8.1, 10.65]
        for i, step in enumerate(steps):
            if not step:
                continue
            add_card(slide, x_positions[i], y, 1.75, 0.55, step, "", fill=LIGHT_GRAY, line=MID_GRAY, title_color=TEXT, title_size=11.5)
            if i < len(steps) - 1 and steps[i + 1]:
                add_arrow(slide, x_positions[i] + 1.75, y + 0.28, x_positions[i + 1] - 0.08, y + 0.28, color=color, width=1.5)
        if name == "遥控":
            add_arrow(slide, 10.35, y + 0.52, 3.05, y + 0.52, color=color, width=1.2, dashed=True)
        if name == "遥测":
            add_arrow(slide, 8.1, y + 0.28, 5.47, y + 0.28, color=color, width=1.5)
            add_arrow(slide, 5.55, y + 0.28, 4.67, y + 0.28, color=color, width=1.5)
    add_card(slide, 1.35, 6.25, 10.7, 0.55, "图中精华：三层架构不是静态分层，而是约束遥控、遥测、上注、数传的执行路径。", fill=WHITE, line=MID_GRAY, title_color=TEXT, title_size=13)


def slide_sdft(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title(slide, "图 4 SDFT 跨层容错关系", "故障进入软件层后，重点是控制传播范围并维持关键功能。")
    levels = [
        ("空间扰动", "辐射 / 断连 / 节点失联 / 能源不足", LIGHT_RED, RED),
        ("软件表现", "实例失效 / 消息缺失 / 状态偏离 / 资源不足", LIGHT_AMBER, AMBER),
        ("SDFT 三层", "运行服务层：恢复服务\n数据通信层：补偿状态\n系统自适应层：保障关键任务", LIGHT_BLUE, BLUE),
        ("目标", "限制传播范围，维持关键功能", LIGHT_GREEN, GREEN),
    ]
    y = 1.35
    for i, (t, b, f, c) in enumerate(levels):
        h = 0.85 if i != 2 else 1.2
        add_card(slide, 3.0, y, 7.35, h, t, b, fill=f, line=c, title_color=c, title_size=16, body_size=13)
        if i < len(levels) - 1:
            add_arrow(slide, 6.68, y + h + 0.04, 6.68, y + h + 0.43, color=MUTED)
        y += h + 0.55
    add_card(slide, 0.72, 2.65, 1.95, 1.4, "边界", "不替代硬件加固\n补充软件传播路径", fill=WHITE, line=MID_GRAY, title_color=NAVY, title_size=14, body_size=11.5)
    add_card(slide, 10.72, 2.65, 1.95, 1.4, "放置", "建议放在三层机制\n讲完之后", fill=WHITE, line=MID_GRAY, title_color=NAVY, title_size=14, body_size=11.5)


def slide_daemon(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title(slide, "可选图 Daemon 分级恢复流程", "如果保留表格，可以不画；如果想突出工程闭环，建议画成状态机。")
    steps = [
        ("健康事实", "探针 / 心跳\n接口超时 / BA状态码", LIGHT_BLUE, BLUE),
        ("异常计数", "Daemon记录\n判断频率与阈值", LIGHT_CYAN, CYAN),
        ("初级恢复", "重启服务\n受限重试", LIGHT_GREEN, GREEN),
        ("升级处置", "切换备份\n回滚版本", LIGHT_AMBER, AMBER),
        ("系统处置", "遥测告警\n任务降级 / 安全策略", LIGHT_RED, RED),
    ]
    xs = [0.65, 3.1, 5.55, 8.0, 10.45]
    for i, (t, b, f, c) in enumerate(steps):
        add_card(slide, xs[i], 2.1, 1.9, 1.4, t, b, fill=f, line=c, title_color=c, title_size=14.5, body_size=11.5)
        if i < len(steps) - 1:
            add_arrow(slide, xs[i] + 1.9, 2.8, xs[i + 1] - 0.1, 2.8, color=MUTED)
    add_card(slide, 5.08, 4.5, 3.15, 0.85, "看门狗兜底", "Daemon自身异常时复位", fill=LIGHT_PURPLE, line=PURPLE, title_color=PURPLE, title_size=15, body_size=12)
    add_arrow(slide, 6.65, 4.47, 6.65, 3.66, color=PURPLE, dashed=True)
    add_card(slide, 1.1, 6.25, 11.1, 0.55, "图中精华：探针只提供事实，Daemon负责把事实转成分级恢复动作。", fill=WHITE, line=MID_GRAY, title_color=TEXT, title_size=13)


def slide_overview(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title(slide, "推荐图表配置", "图负责讲逻辑，表负责列边界。")
    add_card(slide, 0.75, 1.45, 5.8, 4.45, "建议保留 / 重画为图", "1. 任务边界与运行适配逻辑\n2. SAL--Platform--BA 三层架构\n3. 四类业务链路流转\n4. SDFT 跨层容错关系\n5. Daemon分级恢复流程（可选）", fill=LIGHT_BLUE, line=BLUE, title_color=BLUE, title_size=18, body_size=14)
    add_card(slide, 7.05, 1.45, 5.55, 4.45, "建议保留为表", "1. 当前阶段与未来阶段目标区分\n2. 地面云原生与星载云原生假设对比\n3. 三层职责与更新边界\n\n如果篇幅紧：优先保留 4 图 3 表。", fill=LIGHT_GREEN, line=GREEN, title_color=GREEN, title_size=18, body_size=14)
    add_textbox(slide, 1.05, 6.45, 11.5, 0.32, "统一视觉建议：每张图只保留一个主结论；每个框不超过 4 个关键词；避免把表格文字原样搬进图中。", size=12.5, color=MUTED, align=PP_ALIGN.CENTER)


def main():
    prs = prs_new()
    slide_cover(prs)
    slide_task_boundary(prs)
    slide_phase_targets(prs)
    slide_architecture(prs)
    slide_business_flows(prs)
    slide_sdft(prs)
    slide_daemon(prs)
    slide_overview(prs)
    prs.save(OUT)


if __name__ == "__main__":
    main()
