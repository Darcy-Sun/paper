from pathlib import Path
from html import escape


ROOT = Path(__file__).resolve().parent


def mx_cell(cell_id, value, x, y, w, h, style, parent="1"):
    return (
        f'<mxCell id="{cell_id}" value="{escape(value)}" style="{style}" '
        f'vertex="1" parent="{parent}"><mxGeometry x="{x}" y="{y}" '
        f'width="{w}" height="{h}" as="geometry"/></mxCell>'
    )


def mx_edge(edge_id, source, target, value=""):
    return (
        f'<mxCell id="{edge_id}" value="{escape(value)}" '
        'style="endArrow=classic;html=1;rounded=0;strokeWidth=1.5;'
        'strokeColor=#3b3b3b;edgeStyle=orthogonalEdgeStyle;" edge="1" '
        f'parent="1" source="{source}" target="{target}">'
        '<mxGeometry relative="1" as="geometry"/></mxCell>'
    )


BOX = (
    "rounded=0;whiteSpace=wrap;html=1;fillColor=#FFFFFF;"
    "strokeColor=#333333;strokeWidth=1.4;fontFamily=PingFang SC;"
    "fontSize=15;fontColor=#111111;align=center;verticalAlign=middle;"
)
HEAD = (
    "rounded=0;whiteSpace=wrap;html=1;fillColor=#F4F7FB;"
    "strokeColor=#1f3a5f;strokeWidth=1.8;fontFamily=PingFang SC;"
    "fontSize=17;fontStyle=1;fontColor=#111111;align=center;verticalAlign=middle;"
)
TITLE = (
    "text;html=1;strokeColor=none;fillColor=none;align=left;"
    "verticalAlign=middle;whiteSpace=wrap;rounded=0;fontFamily=PingFang SC;"
    "fontSize=26;fontStyle=1;fontColor=#111111;"
)


def drawio_file(name, title, cells, width=1200, height=760):
    body = "\n".join(cells)
    xml = f'''<mxfile host="app.diagrams.net" modified="2026-06-02T00:00:00.000Z" agent="Codex" version="24.7.17" type="device">
  <diagram id="{name}" name="Page-1">
    <mxGraphModel dx="{width}" dy="{height}" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="{width}" pageHeight="{height}" background="#ffffff" math="0" shadow="0">
      <root>
        <mxCell id="0"/>
        <mxCell id="1" parent="0"/>
        {mx_cell("title", title, 60, 36, 720, 42, TITLE)}
        {body}
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>
'''
    (ROOT / f"{name}.drawio").write_text(xml, encoding="utf-8")


FIGURE_PREAMBLE = r"""
\documentclass[tikz,border=6pt]{standalone}
\usepackage[fontset=none]{ctex}
\setCJKmainfont[
  Path=/System/Library/Fonts/Supplemental/,
  BoldFont=Songti.ttc,
  ItalicFont=Songti.ttc
]{Songti.ttc}
\setCJKsansfont[
  Path=/System/Library/Fonts/Supplemental/,
  BoldFont=Songti.ttc
]{Songti.ttc}
\setCJKmonofont[
  Path=/System/Library/Fonts/Supplemental/
]{Songti.ttc}
"""


FIGURES = {
    "fig1_evolution_drivers": r"""
""" + FIGURE_PREAMBLE + r"""
\usetikzlibrary{arrows.meta,positioning,fit,calc,backgrounds}
\begin{document}
\begin{tikzpicture}[
  font=\rmfamily\small,
  group/.style={draw=black!45, line width=.7pt, fill=#1, rounded corners=2pt},
  head/.style={font=\rmfamily\small\bfseries, align=center, text=black!88},
  item/.style={draw=black!42, line width=.55pt, rounded corners=2pt, minimum width=3.35cm, minimum height=.78cm, align=center, fill=white, text=black!88},
  arrow/.style={-{Stealth[length=2.5mm]}, line width=.9pt, draw=black!58},
  note/.style={draw=black!42, line width=.55pt, rounded corners=2pt, align=center, fill=gray!7, minimum height=.78cm}
]

\node[item] (d1) at (0, -0.55) {高通量载荷数据};
\node[item, below=.32cm of d1] (d2) {在轨智能处理};
\node[item, below=.32cm of d2] (d3) {多星协同任务};
\node[head, above=.34cm of d1] (dh) {任务需求变化};

\node[item, right=1.55cm of d1] (b1) {先存储后下传受限};
\node[item, below=.32cm of b1] (b2) {功能耦合与升级成本};
\node[item, below=.32cm of b2] (b3) {算力孤岛与静态分配};
\node[head, above=.34cm of b1] (bh) {传统体系瓶颈};

\node[item, right=1.55cm of b1] (r1) {模块化服务封装};
\node[item, below=.32cm of r1] (r2) {异构资源池化};
\node[item, below=.32cm of r2] (r3) {轻量自治编排};
\node[head, above=.34cm of r1] (rh) {云原生架构需求};

\begin{scope}[on background layer]
  \node[group=blue!5, fit=(dh)(d1)(d2)(d3), inner sep=.22cm] (dg) {};
  \node[group=orange!8, fit=(bh)(b1)(b2)(b3), inner sep=.22cm] (bg) {};
  \node[group=green!7, fit=(rh)(r1)(r2)(r3), inner sep=.22cm] (rg) {};
\end{scope}

\draw[arrow] (dg.east) -- node[above, font=\small, text=black!72] {驱动} (bg.west);
\draw[arrow] (bg.east) -- node[above, font=\small, text=black!72] {转化为} (rg.west);

\node[note, below=.72cm of b3, minimum width=10.8cm] (s) {空间约束形成适配边界：SWaP约束、辐射软错误、弱连接网络、实时性与可验证性};
\end{tikzpicture}
\end{document}
""",
    "fig2_constraint_mapping": r"""
""" + FIGURE_PREAMBLE + r"""
\usetikzlibrary{arrows.meta,positioning,fit,backgrounds}
\begin{document}
\begin{tikzpicture}[
  font=\rmfamily\small,
  head/.style={draw=black!55, line width=.7pt, minimum width=3.1cm, minimum height=.8cm, align=center, fill=black!5, font=\rmfamily\small\bfseries},
  cell/.style={draw=black!42, line width=.55pt, minimum width=3.1cm, minimum height=.82cm, align=center, fill=white},
  rowlabel/.style={draw=black!42, line width=.55pt, minimum width=3.1cm, minimum height=.82cm, align=center, fill=blue!5, font=\rmfamily\small\bfseries},
  arrow/.style={-{Stealth[length=2.2mm]}, line width=.7pt, draw=black!58}
]
\node[head] (h0) at (0, 0) {约束类型};
\node[head, right=.55cm of h0] (h1) {设计原则};
\node[head, right=.55cm of h1] (h2) {关键机制};
\node[head, right=.55cm of h2] (h3) {主要目标};

\node[rowlabel, below=.38cm of h0] (c1) {资源约束};
\node[cell, right=.55cm of c1] (p1) {低开销与可验证};
\node[cell, right=.55cm of p1] (m1) {轻量运行时\\镜像裁剪};
\node[cell, right=.55cm of m1] (o1) {降低常驻开销\\缩短恢复时间};

\node[rowlabel, below=.34cm of c1] (c2) {能源约束};
\node[cell, right=.55cm of c2] (p2) {任务分级保障};
\node[cell, right=.55cm of p2] (m2) {能量感知调度\\优雅降级};
\node[cell, right=.55cm of m2] (o2) {保障生命线服务\\控制非关键负载};

\node[rowlabel, below=.34cm of c2] (c3) {链路约束};
\node[cell, right=.55cm of c3] (p3) {失联自治};
\node[cell, right=.55cm of p3] (m3) {异步队列\\DTN存储转发};
\node[cell, right=.55cm of m3] (o3) {支持断连运行\\链路恢复后同步};

\node[rowlabel, below=.34cm of c3] (c4) {拓扑约束};
\node[cell, right=.55cm of c4] (p4) {动态服务发现};
\node[cell, right=.55cm of p4] (m4) {链路预测\\路由与缓存协同};
\node[cell, right=.55cm of m4] (o4) {适应星座变化\\减少误判失效};

\node[rowlabel, below=.34cm of c4] (c5) {辐射约束};
\node[cell, right=.55cm of c5] (p5) {故障可检测可恢复};
\node[cell, right=.55cm of p5] (m5) {校验、检查点\\副本重启};
\node[cell, right=.55cm of m5] (o5) {限制状态污染\\提高服务连续性};

\foreach \i in {1,2,3,4,5}{
  \draw[arrow] (c\i) -- (p\i);
  \draw[arrow] (p\i) -- (m\i);
  \draw[arrow] (m\i) -- (o\i);
}

\begin{scope}[on background layer]
  \node[draw=black!25, fill=gray!3, rounded corners=2pt, fit=(h0)(h3)(c5)(o5), inner sep=.18cm] {};
\end{scope}
\end{tikzpicture}
\end{document}
""",
    "fig3_sdft_cross_layer": r"""
""" + FIGURE_PREAMBLE + r"""
\usetikzlibrary{arrows.meta,positioning,fit,backgrounds}
\begin{document}
\begin{tikzpicture}[
  font=\rmfamily\small,
  head/.style={draw=black!55, line width=.7pt, minimum height=.78cm, align=center, fill=black!5, font=\rmfamily\small\bfseries},
  cell/.style={draw=black!42, line width=.55pt, minimum height=.86cm, align=center, fill=white},
  layer/.style={draw=blue!55!black, line width=.7pt, minimum height=.86cm, align=center, fill=blue!5, font=\rmfamily\small\bfseries},
  arrow/.style={-{Stealth[length=2.2mm]}, line width=.7pt, draw=black!58}
]
\node[head, minimum width=2.45cm] (h0) at (0, 0) {故障来源};
\node[head, minimum width=3.0cm, right=.5cm of h0] (h1) {作用层次};
\node[head, minimum width=4.2cm, right=.5cm of h1] (h2) {典型机制};
\node[head, minimum width=3.0cm, right=.5cm of h2] (h3) {容错目标};

\node[cell, minimum width=2.45cm, below=.36cm of h0] (f1) {能源波动\\辐射风险};
\node[layer, minimum width=3.0cm, right=.5cm of f1] (l1) {系统自适应层};
\node[cell, minimum width=4.2cm, right=.5cm of l1] (m1) {任务分级、优雅降级\\生命线服务保障};
\node[cell, minimum width=3.0cm, right=.5cm of m1] (g1) {关键功能连续};

\node[cell, minimum width=2.45cm, below=.32cm of f1] (f2) {进程崩溃\\服务失联};
\node[layer, minimum width=3.0cm, right=.5cm of f2] (l2) {运行服务层};
\node[cell, minimum width=4.2cm, right=.5cm of l2] (m2) {副本表决、健康探针\\检查点恢复};
\node[cell, minimum width=3.0cm, right=.5cm of m2] (g2) {快速隔离与恢复};

\node[cell, minimum width=2.45cm, below=.32cm of f2] (f3) {链路中断\\状态分叉};
\node[layer, minimum width=3.0cm, right=.5cm of f3] (l3) {数据通信层};
\node[cell, minimum width=4.2cm, right=.5cm of l3] (m3) {EDAC校验、DTN重放\\CRDT合并};
\node[cell, minimum width=3.0cm, right=.5cm of m3] (g3) {状态可追溯可合并};

\node[cell, minimum width=2.45cm, below=.32cm of f3] (f4) {位翻转\\资源异常};
\node[layer, minimum width=3.0cm, right=.5cm of f4] (l4) {基础支撑层};
\node[cell, minimum width=4.2cm, right=.5cm of l4] (m4) {隔离沙箱、只读镜像\\资源状态监测};
\node[cell, minimum width=3.0cm, right=.5cm of m4] (g4) {限制状态污染};

\foreach \i in {1,2,3,4}{
  \draw[arrow] (f\i) -- (l\i);
  \draw[arrow] (l\i) -- (m\i);
  \draw[arrow] (m\i) -- (g\i);
}

\begin{scope}[on background layer]
  \node[draw=black!25, fill=gray!3, rounded corners=2pt, fit=(h0)(h3)(f4)(g4), inner sep=.18cm] {};
\end{scope}
\end{tikzpicture}
\end{document}
""",
    "fig4_dtn_store_forward": r"""
""" + FIGURE_PREAMBLE + r"""
\usetikzlibrary{arrows.meta,positioning,calc}
\begin{document}
\begin{tikzpicture}[
  font=\rmfamily\small,
  nodebox/.style={draw=black!70, line width=.7pt, minimum width=2.6cm, minimum height=.95cm, align=center, fill=white},
  bus/.style={draw=blue!55!black, line width=.85pt, minimum width=2.75cm, minimum height=.95cm, align=center, fill=blue!5, font=\rmfamily\small\bfseries},
  note/.style={draw=black!42, line width=.55pt, rounded corners=2pt, align=center, fill=gray!6, minimum height=.62cm},
  arrow/.style={-{Stealth[length=2.35mm]}, line width=.75pt, draw=black!65}
]
\node[nodebox] (s1) {卫星 A\\遥感微服务};
\node[bus, right=.82cm of s1] (p1) {边车代理\\请求封装};
\node[nodebox, right=.82cm of p1] (q) {本地可靠队列\\MRAM / 日志};
\node[bus, right=.82cm of q] (link) {链路窗口\\激光 / 微波};
\node[nodebox, right=.82cm of link] (s2) {卫星 B\\处理微服务};

\node[note, above=.72cm of link, xshift=-1.05cm, minimum width=5.4cm] (available)
  {链路可用：优先执行低时延服务调用};
\node[note, below=.72cm of q, xshift=.78cm, minimum width=7.1cm] (stored)
  {链路中断：请求写入可靠队列；恢复后重放、去重和合并};

\draw[arrow] (s1) -- (p1);
\draw[arrow] (p1) -- (q);
\draw[arrow] (q) -- (link);
\draw[arrow] (link) -- (s2);
\draw[arrow, dashed] (available.south) -- ($(link.north)+(0,.08)$);
\draw[arrow, dashed] (stored.north) -- ($(q.south)+(0,-.08)$);
\end{tikzpicture}
\end{document}
""",
    "fig5_nmr_checkpoint": r"""
""" + FIGURE_PREAMBLE + r"""
\usetikzlibrary{arrows.meta,positioning}
\begin{document}
\begin{tikzpicture}[
  font=\sffamily,
  box/.style={draw=black!80, line width=.75pt, minimum width=2.75cm, minimum height=.95cm, align=center, fill=white},
  head/.style={draw=blue!55!black, line width=.9pt, minimum width=2.9cm, minimum height=1.0cm, align=center, fill=blue!5, font=\sffamily\bfseries},
  arrow/.style={-{Stealth[length=2.5mm]}, line width=.8pt, draw=black!75}
]
\node[head] (req) {关键请求};
\node[box, right=1.0cm of req, yshift=1.15cm] (r1) {副本 1\\正常输出};
\node[box, right=1.0cm of req] (r2) {副本 2\\位翻转异常};
\node[box, right=1.0cm of req, yshift=-1.15cm] (r3) {副本 3\\正常输出};
\node[head, right=1.25cm of r2] (vote) {多数表决\\剔除异常};
\node[box, right=1.15cm of vote] (out) {可信结果\\继续服务};
\node[box, below=1.15cm of vote] (ckpt) {检查点快照\\崩溃后恢复};
\draw[arrow] (req) -- (r1);
\draw[arrow] (req) -- (r2);
\draw[arrow] (req) -- (r3);
\draw[arrow] (r1) -- (vote);
\draw[arrow] (r2) -- (vote);
\draw[arrow] (r3) -- (vote);
\draw[arrow] (vote) -- (out);
\draw[arrow, dashed] (r2) -- node[right, font=\small] {重启 / 回滚} (ckpt);
\draw[arrow, dashed] (ckpt) -- (r2);
\end{tikzpicture}
\end{document}
""",
    "fig6_energy_scheduler": r"""
""" + FIGURE_PREAMBLE + r"""
\usetikzlibrary{arrows.meta,positioning}
\begin{document}
\begin{tikzpicture}[
  font=\sffamily,
  box/.style={draw=black!80, line width=.75pt, minimum width=3.05cm, minimum height=.95cm, align=center, fill=white},
  head/.style={draw=blue!55!black, line width=.9pt, minimum width=3.05cm, minimum height=.95cm, align=center, fill=blue!5, font=\sffamily\bfseries},
  arrow/.style={-{Stealth[length=2.4mm]}, line width=.8pt, draw=black!75}
]
\node[head] (m) {监测输入};
\node[box, below=.45cm of m] (m1) {电池 DoD / 发电功率};
\node[box, below=.35cm of m1] (m2) {辐射区 / 链路窗口};
\node[box, below=.35cm of m2] (m3) {任务优先级 / 截止期};
\node[head, right=1.25cm of m] (s) {能量感知调度器};
\node[box, below=.45cm of s] (s1) {评分：能量 + 算力 + 风险};
\node[box, below=.35cm of s1] (s2) {选择节点 / 迁移副本};
\node[box, below=.35cm of s2] (s3) {触发熔断或降级};
\node[head, right=1.25cm of s] (a) {执行策略};
\node[box, below=.45cm of a] (a1) {核心服务保活\\姿轨控 / 遥测};
\node[box, below=.35cm of a1] (a2) {非核心服务暂停\\渲染 / 清洗};
\node[box, below=.35cm of a2] (a3) {恢复后自动唤醒};
\draw[arrow] (m) -- (s);
\draw[arrow] (m1) -- (s1);
\draw[arrow] (m2) -- (s1);
\draw[arrow] (m3) -- (s1);
\draw[arrow] (s) -- (a);
\draw[arrow] (s1) -- (a1);
\draw[arrow] (s2) -- (a2);
\draw[arrow] (s3) -- (a3);
\end{tikzpicture}
\end{document}
""",
}


def tex_file(name, body):
    (ROOT / f"{name}.tex").write_text(body.strip() + "\n", encoding="utf-8")


def make_drawio_sources():
    drawio_file(
        "fig1_evolution_drivers",
        "星载软件云原生化的演进逻辑与架构需求",
        [
            mx_cell("g1", "", 55, 75, 260, 278, "rounded=0;whiteSpace=wrap;html=1;fillColor=#F4F7FB;strokeColor=#A9B9CF;strokeWidth=1.3;", parent="1"),
            mx_cell("g2", "", 375, 75, 260, 278, "rounded=0;whiteSpace=wrap;html=1;fillColor=#FFF7EC;strokeColor=#D8B67A;strokeWidth=1.3;", parent="1"),
            mx_cell("g3", "", 695, 75, 260, 278, "rounded=0;whiteSpace=wrap;html=1;fillColor=#F1FAF4;strokeColor=#91BA9E;strokeWidth=1.3;", parent="1"),
            mx_cell("h1", "任务需求变化", 85, 92, 200, 38, HEAD),
            mx_cell("h2", "传统体系瓶颈", 405, 92, 200, 38, HEAD),
            mx_cell("h3", "云原生架构需求", 725, 92, 200, 38, HEAD),
            mx_cell("d1", "高通量载荷数据", 90, 157, 190, 42, BOX),
            mx_cell("d2", "在轨智能处理", 90, 212, 190, 42, BOX),
            mx_cell("d3", "多星协同任务", 90, 267, 190, 42, BOX),
            mx_cell("b1", "先存储后下传受限", 410, 157, 190, 42, BOX),
            mx_cell("b2", "功能耦合与升级成本", 410, 212, 190, 42, BOX),
            mx_cell("b3", "算力孤岛与静态分配", 410, 267, 190, 42, BOX),
            mx_cell("r1", "模块化服务封装", 730, 157, 190, 42, BOX),
            mx_cell("r2", "异构资源池化", 730, 212, 190, 42, BOX),
            mx_cell("r3", "轻量自治编排", 730, 267, 190, 42, BOX),
            mx_cell("note", "空间约束形成适配边界：SWaP约束、辐射软错误、弱连接网络、实时性与可验证性", 170, 422, 690, 48, BOX),
            mx_edge("e1", "g1", "g2", "驱动"),
            mx_edge("e2", "g2", "g3", "转化为"),
        ],
    )
    drawio_file(
        "fig2_constraint_mapping",
        "空间约束下星载云原生适配的设计原则与关键机制",
        [
            mx_cell("h0", "约束类型", 60, 70, 150, 46, HEAD),
            mx_cell("h1", "设计原则", 265, 70, 210, 46, HEAD),
            mx_cell("h2", "关键机制", 530, 70, 230, 46, HEAD),
            mx_cell("h3", "主要目标", 815, 70, 255, 46, HEAD),
            *[
                mx_cell(f"c{i}", c, 60, 150 + (i - 1) * 80, 150, 50, HEAD)
                for i, c in enumerate(["资源约束", "能源约束", "链路约束", "拓扑约束", "辐射约束"], 1)
            ],
            *[
                mx_cell(f"p{i}", c, 265, 150 + (i - 1) * 80, 210, 50, BOX)
                for i, c in enumerate(["低开销与可验证", "任务分级保障", "失联自治", "动态服务发现", "故障可检测可恢复"], 1)
            ],
            *[
                mx_cell(f"m{i}", c, 530, 150 + (i - 1) * 80, 230, 50, BOX)
                for i, c in enumerate(["轻量运行时\n镜像裁剪", "能量感知调度\n优雅降级", "异步队列\nDTN存储转发", "链路预测\n路由与缓存协同", "校验、检查点\n副本重启"], 1)
            ],
            *[
                mx_cell(f"o{i}", c, 815, 150 + (i - 1) * 80, 255, 50, BOX)
                for i, c in enumerate(["降低常驻开销\n缩短恢复时间", "保障生命线服务\n控制非关键负载", "支持断连运行\n链路恢复后同步", "适应星座变化\n减少误判失效", "限制状态污染\n提高服务连续性"], 1)
            ],
            *[mx_edge(f"cp{i}", f"c{i}", f"p{i}") for i in range(1, 6)],
            *[mx_edge(f"pm{i}", f"p{i}", f"m{i}") for i in range(1, 6)],
            *[mx_edge(f"mo{i}", f"m{i}", f"o{i}") for i in range(1, 6)],
        ],
    )
    drawio_file(
        "fig3_sdft_cross_layer",
        "星载云原生软件定义容错的跨层作用关系",
        [
            mx_cell("h0", "故障来源", 70, 105, 180, 46, HEAD),
            mx_cell("h1", "作用层次", 305, 105, 220, 46, HEAD),
            mx_cell("h2", "典型机制", 580, 105, 310, 46, HEAD),
            mx_cell("h3", "容错目标", 945, 105, 210, 46, HEAD),
            mx_cell("f1", "能源波动\n辐射风险", 70, 185, 180, 58, BOX),
            mx_cell("l1", "系统自适应层", 305, 185, 220, 58, HEAD),
            mx_cell("m1", "任务分级、优雅降级\n生命线服务保障", 580, 185, 310, 58, BOX),
            mx_cell("g1", "关键功能连续", 945, 185, 210, 58, BOX),
            mx_cell("f2", "进程崩溃\n服务失联", 70, 270, 180, 58, BOX),
            mx_cell("l2", "运行服务层", 305, 270, 220, 58, HEAD),
            mx_cell("m2", "副本表决、健康探针\n检查点恢复", 580, 270, 310, 58, BOX),
            mx_cell("g2", "快速隔离与恢复", 945, 270, 210, 58, BOX),
            mx_cell("f3", "链路中断\n状态分叉", 70, 355, 180, 58, BOX),
            mx_cell("l3", "数据通信层", 305, 355, 220, 58, HEAD),
            mx_cell("m3", "EDAC校验、DTN重放\nCRDT合并", 580, 355, 310, 58, BOX),
            mx_cell("g3", "状态可追溯可合并", 945, 355, 210, 58, BOX),
            mx_cell("f4", "位翻转\n资源异常", 70, 440, 180, 58, BOX),
            mx_cell("l4", "基础支撑层", 305, 440, 220, 58, HEAD),
            mx_cell("m4", "隔离沙箱、只读镜像\n资源状态监测", 580, 440, 310, 58, BOX),
            mx_cell("g4", "限制状态污染", 945, 440, 210, 58, BOX),
            *[mx_edge(f"fl{i}", f"f{i}", f"l{i}") for i in range(1, 5)],
            *[mx_edge(f"lm{i}", f"l{i}", f"m{i}") for i in range(1, 5)],
            *[mx_edge(f"mg{i}", f"m{i}", f"g{i}") for i in range(1, 5)],
        ],
    )
    drawio_file(
        "fig4_dtn_store_forward",
        "弱网环境下的 DTN 存储-转发机制",
        [
            mx_cell("s1", "卫星 A\n遥感微服务", 70, 220, 170, 64, BOX),
            mx_cell("p1", "边车代理\n请求封装", 290, 220, 175, 64, HEAD),
            mx_cell("q", "本地可靠队列\nMRAM / 日志", 515, 220, 190, 64, BOX),
            mx_cell("link", "链路窗口\n激光 / 微波", 755, 220, 175, 64, HEAD),
            mx_cell("s2", "卫星 B\n处理微服务", 980, 220, 170, 64, BOX),
            mx_cell("available", "链路可用：优先执行低时延服务调用", 570, 120, 430, 48, BOX),
            mx_cell("stored", "链路中断：请求写入可靠队列；恢复后重放、去重和合并", 390, 350, 570, 48, BOX),
            mx_edge("e1", "s1", "p1"),
            mx_edge("e2", "p1", "q"),
            mx_edge("e3", "q", "link"),
            mx_edge("e4", "link", "s2"),
            mx_edge("e5", "available", "link"),
            mx_edge("e6", "stored", "q"),
        ],
    )
    drawio_file(
        "fig5_nmr_checkpoint",
        "NMR 多副本表决与检查点恢复",
        [
            mx_cell("req", "关键请求", 70, 230, 155, 64, HEAD),
            mx_cell("r1", "副本 1\n正常输出", 330, 125, 160, 62, BOX),
            mx_cell("r2", "副本 2\n位翻转异常", 330, 230, 160, 62, BOX),
            mx_cell("r3", "副本 3\n正常输出", 330, 335, 160, 62, BOX),
            mx_cell("vote", "多数表决\n剔除异常", 615, 230, 160, 64, HEAD),
            mx_cell("out", "可信结果\n继续服务", 875, 230, 160, 64, BOX),
            mx_cell("ckpt", "检查点快照\n崩溃后恢复", 610, 385, 175, 64, BOX),
            mx_edge("e1", "req", "r1"),
            mx_edge("e2", "req", "r2"),
            mx_edge("e3", "req", "r3"),
            mx_edge("e4", "r1", "vote"),
            mx_edge("e5", "r2", "vote"),
            mx_edge("e6", "r3", "vote"),
            mx_edge("e7", "vote", "out"),
            mx_edge("e8", "r2", "ckpt", "回滚"),
        ],
    )
    drawio_file(
        "fig6_energy_scheduler",
        "能量感知调度与优雅降级流程",
        [
            mx_cell("m", "监测输入", 85, 115, 210, 54, HEAD),
            mx_cell("m1", "电池 DoD / 发电功率", 85, 205, 210, 54, BOX),
            mx_cell("m2", "辐射区 / 链路窗口", 85, 285, 210, 54, BOX),
            mx_cell("m3", "任务优先级 / 截止期", 85, 365, 210, 54, BOX),
            mx_cell("s", "能量感知调度器", 430, 115, 230, 54, HEAD),
            mx_cell("s1", "评分：能量 + 算力 + 风险", 430, 205, 230, 54, BOX),
            mx_cell("s2", "选择节点 / 迁移副本", 430, 285, 230, 54, BOX),
            mx_cell("s3", "触发熔断或降级", 430, 365, 230, 54, BOX),
            mx_cell("a", "执行策略", 800, 115, 230, 54, HEAD),
            mx_cell("a1", "核心服务保活\n姿轨控 / 遥测", 800, 205, 230, 54, BOX),
            mx_cell("a2", "非核心服务暂停\n渲染 / 清洗", 800, 285, 230, 54, BOX),
            mx_cell("a3", "恢复后自动唤醒", 800, 365, 230, 54, BOX),
            mx_edge("e1", "m", "s"),
            mx_edge("e2", "s", "a"),
            mx_edge("e3", "m1", "s1"),
            mx_edge("e4", "m2", "s1"),
            mx_edge("e5", "m3", "s1"),
            mx_edge("e6", "s1", "a1"),
            mx_edge("e7", "s2", "a2"),
            mx_edge("e8", "s3", "a3"),
        ],
    )


if __name__ == "__main__":
    make_drawio_sources()
    for fig_name, fig_body in FIGURES.items():
        tex_file(fig_name, fig_body)
