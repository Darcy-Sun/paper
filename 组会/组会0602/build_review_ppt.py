import os
import struct
import zipfile
from datetime import datetime
from xml.sax.saxutils import escape


OUT_DIR = os.path.dirname(__file__)
ASSET_DIR = os.path.join(OUT_DIR, "assets")
PPTX_PATH = os.path.join(OUT_DIR, "组会-0602.pptx")
SCRIPT_PATH = os.path.join(OUT_DIR, "汇报思路.md")
PLAN_PATH = os.path.join(OUT_DIR, "制作思路.md")

SLIDE_W = 13_333_333
SLIDE_H = 7_500_000

NS_A = "http://schemas.openxmlformats.org/drawingml/2006/main"
NS_R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
NS_P = "http://schemas.openxmlformats.org/presentationml/2006/main"


def png_size(path):
    with open(path, "rb") as f:
        sig = f.read(24)
    if sig[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"Not a PNG: {path}")
    return struct.unpack(">II", sig[16:24])


def emu(v):
    return int(v)


def color_hex(value):
    return value.replace("#", "").upper()


def text_runs(text, size=24, bold=False, color="2B2B2B"):
    text = text or ""
    props = f'<a:rPr lang="zh-CN" sz="{int(size * 100)}"'
    if bold:
        props += ' b="1"'
    props += f'><a:solidFill><a:srgbClr val="{color_hex(color)}"/></a:solidFill><a:latin typeface="Microsoft YaHei"/><a:ea typeface="Microsoft YaHei"/></a:rPr>'
    return f"<a:r>{props}<a:t>{escape(text)}</a:t></a:r>"


def paragraph(text, size=24, bold=False, color="2B2B2B", bullet=False, level=0, align=None):
    ppr = ""
    attrs = []
    if level:
        attrs.append(f'lvl="{level}"')
    if align:
        attrs.append(f'algn="{align}"')
    if attrs or bullet:
        ppr = "<a:pPr " + " ".join(attrs) + ">"
        if bullet:
            ppr += '<a:buChar char="•"/>'
        else:
            ppr += "<a:buNone/>"
        ppr += "</a:pPr>"
    return f"<a:p>{ppr}{text_runs(text, size=size, bold=bold, color=color)}</a:p>"


def textbox(shape_id, x, y, w, h, paragraphs_xml, fill=None, line=None, radius=False):
    prst = "roundRect" if radius else "rect"
    fill_xml = "<a:noFill/>"
    if fill:
        fill_xml = f'<a:solidFill><a:srgbClr val="{color_hex(fill)}"/></a:solidFill>'
    line_xml = "<a:ln><a:noFill/></a:ln>"
    if line:
        line_xml = f'<a:ln w="9000"><a:solidFill><a:srgbClr val="{color_hex(line)}"/></a:solidFill></a:ln>'
    return f"""
<p:sp>
  <p:nvSpPr><p:cNvPr id="{shape_id}" name="TextBox {shape_id}"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>
  <p:spPr>
    <a:xfrm><a:off x="{emu(x)}" y="{emu(y)}"/><a:ext cx="{emu(w)}" cy="{emu(h)}"/></a:xfrm>
    <a:prstGeom prst="{prst}"><a:avLst/></a:prstGeom>
    {fill_xml}
    {line_xml}
  </p:spPr>
  <p:txBody><a:bodyPr wrap="square" lIns="120000" rIns="120000" tIns="70000" bIns="70000"/><a:lstStyle/>{paragraphs_xml}</p:txBody>
</p:sp>"""


def rect(shape_id, x, y, w, h, fill, line=None, radius=False):
    return textbox(shape_id, x, y, w, h, "", fill=fill, line=line, radius=radius)


def image(shape_id, rel_id, x, y, w, h):
    return f"""
<p:pic>
  <p:nvPicPr><p:cNvPr id="{shape_id}" name="Picture {shape_id}"/><p:cNvPicPr/><p:nvPr/></p:nvPicPr>
  <p:blipFill><a:blip r:embed="{rel_id}"/><a:stretch><a:fillRect/></a:stretch></p:blipFill>
  <p:spPr><a:xfrm><a:off x="{emu(x)}" y="{emu(y)}"/><a:ext cx="{emu(w)}" cy="{emu(h)}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr>
</p:pic>"""


def fit_image(path, box_x, box_y, box_w, box_h):
    pw, ph = png_size(path)
    scale = min(box_w / pw, box_h / ph)
    w = int(pw * scale)
    h = int(ph * scale)
    x = int(box_x + (box_w - w) / 2)
    y = int(box_y + (box_h - h) / 2)
    return x, y, w, h


def title_block(title, subtitle=None):
    xml = textbox(20, 600000, 260000, 11_900_000, 600000, paragraph(title, 25, True, "19324A"))
    if subtitle:
        xml += textbox(21, 600000, 850000, 11_900_000, 350000, paragraph(subtitle, 14, False, "6B7280"))
    xml += rect(22, 600000, 1_210_000, 11_900_000, 22_000, "2F6BFF")
    return xml


def bullet_box(shape_id, x, y, w, h, title, bullets, accent="2F6BFF"):
    ps = paragraph(title, 17, True, "19324A")
    for b in bullets:
        ps += paragraph(b, 13.5, False, "2B2B2B", bullet=True)
    return textbox(shape_id, x, y, w, h, ps, fill="FFFFFF", line="D9E2F2", radius=True)


def tag(shape_id, x, y, text, fill="EAF1FF", color="1E4DB7"):
    return textbox(shape_id, x, y, 2_180_000, 420_000, paragraph(text, 12.5, True, color, align="ctr"), fill=fill, line="C7D7FE", radius=True)


slides = [
    {
        "title": "基于云原生的太空超算软件架构设计与容错机制研究",
        "subtitle": "组会汇报 | 综述文章阶段性成果",
        "kind": "cover",
    },
    {
        "title": "汇报主线",
        "subtitle": "从研究问题到架构模型，再到容错机制与后续修改方向",
        "bullets": [
            "研究对象：星载云原生太空超算软件体系，而不是单一容器或单机系统",
            "核心问题：地面云原生机制进入空间环境后，哪些可以借鉴，哪些必须改造",
            "文章结构：演进需求、空间适配、软件定义容错、分层参考模型、总结展望",
        ],
    },
    {
        "title": "为什么需要星载云原生",
        "subtitle": "任务需求变化推动星载软件从单体控制走向分布式资源组织",
        "image": "fig1_evolution_drivers.png",
        "bullets": [
            "高分辨率遥感、在轨智能处理和多星协同带来更高吞吐与实时处理需求",
            "传统星载软件确定性强，但功能耦合、资源静态分配和升级验证成本较高",
            "云原生的价值在于应用解耦、运行隔离、资源抽象和自治运维能力",
        ],
    },
    {
        "title": "地面云原生不能直接搬到太空",
        "subtitle": "太空环境改变了云原生架构的基本假设",
        "bullets": [
            "地面假设：资源相对充足、网络稳定、控制面持续可达、运维条件完备",
            "空间约束：SWaP限制、辐射软错误、链路间歇、节点失联和在轨维修困难",
            "结论：星载云原生应理解为空间约束下的轻量化、自治化和容错化改造",
        ],
        "cards": [
            ("SWaP", "限制常驻控制面和运行时开销"),
            ("辐射", "引发SEU等软错误"),
            ("弱连接", "挑战同步调用和集中运维"),
            ("不可达", "要求在轨自治与可恢复"),
        ],
    },
    {
        "title": "空间约束如何转化为设计原则",
        "subtitle": "用一张图建立“约束--原则--机制--目标”的映射",
        "image": "fig2_constraint_mapping.png",
        "bullets": [
            "低开销运行对应轻量容器、Wasm和MicroVM等候选运行载体",
            "资源可描述对应CPU/GPU/FPGA、能量、链路窗口和可靠性等级的统一视图",
            "失联自治和任务分级对应边缘编排、弱连接通信与降级恢复机制",
        ],
    },
    {
        "title": "五类适配机制的逻辑顺序",
        "subtitle": "运行载体、资源视图、编排控制、网络可达和通信语义逐层展开",
        "flow": [
            ("运行时轻量化", "服务以何种形式执行"),
            ("异构资源抽象", "服务依靠哪些资源执行"),
            ("自治编排调度", "任务何时何处运行"),
            ("动态网络控制", "服务何时经由何处可达"),
            ("弱连接通信", "不可持续可达时如何交换状态"),
        ],
    },
    {
        "title": "弱连接通信：从持续在线转向可缓存、可重放",
        "subtitle": "DTN机制为间歇链路提供通信抽象",
        "image": "fig4_dtn_store_forward.png",
        "bullets": [
            "链路可用时优先同步调用，链路中断时进入可靠队列和日志",
            "链路恢复后进行重放、去重、认证和一致性合并",
            "通信机制必须按任务语义区分可延迟数据与必须实时确认的控制数据",
        ],
    },
    {
        "title": "为什么需要软件定义容错",
        "subtitle": "云原生运行单元使故障检测、隔离、恢复和降级具备可编排对象",
        "image": "fig3_sdft_cross_layer.png",
        "bullets": [
            "SDFT不是替代硬件加固，而是补充硬件冗余和传统安全模式",
            "作用对象从服务实例扩展到数据状态，再扩展到系统级任务保障",
            "三类机制对应局部服务失效、跨节点状态偏离和系统级资源约束",
        ],
    },
    {
        "title": "运行服务层容错",
        "subtitle": "解决结果是否可信、服务是否可用、任务能否继续执行",
        "image": "fig5_nmr_checkpoint.png",
        "bullets": [
            "关键计算服务可通过NMR或多副本执行降低单点软错误影响",
            "健康探针和控制循环用于服务失联、崩溃和资源异常后的自动恢复",
            "长周期任务需要检查点/恢复，但频率要在恢复时间、写入开销和存储寿命之间折中",
        ],
    },
    {
        "title": "数据通信层容错",
        "subtitle": "在弱连接和软错误条件下维持关键状态不发生不可控偏离",
        "bullets": [
            "关键数据结构需要EDAC、复制、范围检查或控制流检查等软件补充机制",
            "CRDT适合任务日志、健康状态和部分可最终一致数据的断连合并",
            "DTN消息重放和安全认证使传输过程可追溯、可重放、可验证",
        ],
        "cards": [
            ("本地结构", "路由表、调度队列、任务状态机"),
            ("副本合并", "最终一致而非强一致泛化"),
            ("消息传输", "存储--转发、去重、幂等"),
        ],
    },
    {
        "title": "系统自适应与任务降级",
        "subtitle": "故障或资源异常超出局部恢复范围时，需要系统级任务保障",
        "image": "fig6_energy_scheduler.png",
        "bullets": [
            "输入变量包括电池状态、发电功率、辐射风险、链路窗口和任务优先级",
            "资源收缩时优先保障姿轨控、遥测遥控和安全模式等生命线服务",
            "降级不是简单关闭服务，而是通过副本收缩、频率调整和任务迁移集中保障关键功能",
        ],
    },
    {
        "title": "分层参考模型",
        "subtitle": "把适配机制和容错机制组织到同一软件栈中",
        "image": "fig_architecture_overview.png",
        "bullets": [
            "硬件抽象与异构算力虚拟化层提供资源视图和隔离执行环境",
            "星地与星间协同编排调度层负责任务部署、迁移和自治控制",
            "服务网格与数据总线层支撑弱连接通信，应用微服务层落实任务封装与降级策略",
        ],
    },
    {
        "title": "文章当前形成的主要观点",
        "subtitle": "这篇综述不是证明“直接可用”，而是界定“改造路径和适用边界”",
        "bullets": [
            "星载云原生的核心不是把所有航天软件微服务化，而是为可重构载荷和多星协同提供更灵活的软件组织方式",
            "轻量化、自治化和弱连接通信解决“如何运行”和“如何协同”，可靠性仍需跨层容错机制支撑",
            "分层模型的价值在于明确各模块职责，使不同机制在架构层次和容错职责上获得清晰位置",
        ],
    },
    {
        "title": "后续需要继续完善的方向",
        "subtitle": "内容逻辑、配图体系和引用支撑三条线继续收敛",
        "bullets": [
            "内容逻辑：进一步压实第五部分的挑战与展望，避免与前文小结重复",
            "配图体系：保留总览图和机制图，后续按期刊版式调整大小与位置",
            "引用支撑：继续补充星载软件可靠性、软件定义卫星和天基边缘计算的中文文献",
        ],
    },
    {
        "title": "总结",
        "subtitle": "以云原生为软件组织范式，以软件定义容错为可靠性补充",
        "bullets": [
            "研究背景来自太空超算对在轨智能处理、多星协同和弱连接自治的需求",
            "技术主线是空间约束下的轻量运行、资源抽象、自治编排、弱连接通信和跨层容错",
            "最终目标是在灵活可重构与安全可验证之间建立可讨论的架构框架",
        ],
    },
]


scripts = [
    "各位老师、同学大家好。今天我汇报的是自己这篇综述的阶段性内容，题目是《基于云原生的太空超算软件架构设计与容错机制研究》。和上次汇报两篇具体论文不同，这次重点不是拆某一个算法，而是说明我这篇综述目前想建立的主线：为什么太空超算需要云原生思想，地面云原生进入空间环境后必须做哪些改造，以及软件定义容错应该如何嵌入到这个体系里。",
    "这页先给出整体汇报主线。本文的研究对象不是单颗卫星上的某个容器，也不是单机操作系统，而是星载云原生太空超算的软件体系。核心问题可以概括为一句话：地面云原生里哪些机制可以借鉴，哪些机制到了空间环境中必须重构。围绕这个问题，文章分成五个部分：先讲星载软件为什么要向模块化和服务化演进，再讲空间约束下的轻量化与自治化改造，随后讨论软件定义容错，最后提出一个分层参考模型，并在总结里归纳未来挑战。",
    "首先看为什么需要星载云原生。图中左侧是任务需求变化，包括高分辨率遥感、在轨智能处理和多星协同；中间是传统体系的瓶颈，比如功能耦合、资源静态分配和升级验证成本高；右侧对应云原生架构需求。这里需要强调的是，云原生的价值不是简单把Kubernetes搬上卫星，而是提供一种应用解耦、运行隔离、资源抽象和自治运维的组织方式。它让遥感处理、星间路由、智能推理和健康管理等任务有可能以更清晰的边界运行。",
    "但是，地面云原生不能直接搬到太空。地面数据中心默认资源相对充足、网络稳定、控制面持续可达，而且运维条件完备。空间环境正好相反：卫星受到SWaP约束，控制面和运行时不能太重；辐射会引发SEU等软错误；星地和星间链路具有高时延和间歇连接；设备在轨后基本无法物理维修。因此，本文把星载云原生定义为空间约束下的轻量化、自治化和容错化改造，而不是对地面云平台的形式化移植。",
    "这页图是第二部分的核心，它把典型空间约束、设计原则、关键机制和主要目标对应起来。比如，SWaP约束对应低开销运行，因此需要轻量容器、Wasm或MicroVM等候选运行载体；异构硬件和能量约束要求平台形成统一资源视图；链路间歇和节点失联则要求系统具备失联自治、弱连接通信和任务分级保障。这样写的目的，是把后面的五类机制从一个共同的约束来源中引出来，而不是把技术点散乱堆在一起。",
    "具体展开时，我把五类适配机制安排成一个递进顺序。第一是运行时轻量化，回答服务以何种形式执行；第二是异构资源抽象，回答服务依靠哪些资源执行；第三是自治编排调度，回答任务何时何处运行；第四是动态拓扑下的网络控制，回答服务何时经由何处可达；第五是弱连接通信，回答当持续可达不成立时，服务之间如何交换请求、数据和状态。这个顺序从执行单元一直推到通信语义，逻辑上会比简单罗列技术更清楚。",
    "弱连接通信是星载云原生与地面云原生差异很大的地方。地面服务通常默认服务实例健康就意味着网络可访问，但空间网络中，服务运行正常也可能因为链路窗口关闭而无法访问。图中展示的是DTN的存储--转发机制。链路可用时可以同步调用；链路中断时，请求和状态更新进入可靠队列和日志；链路恢复后再重放、去重、认证和合并。也就是说，通信机制从追求持续在线，转向保证可缓存、可重放和可验证。",
    "第三部分进入软件定义容错。这里我想表达的核心是：SDFT不是替代硬件加固，而是补充硬件冗余和传统安全模式。云原生体系把任务封装成容器实例、服务副本和可管理状态，因此故障检测、隔离、恢复和降级就有了可编排对象。图中从底层硬件抽象、运行服务、数据通信到系统自适应，刻画了软错误、断连和能源异常如何被不同层面的机制处理。",
    "运行服务层首先处理的是服务实例和任务进程本身。对于关键计算，可以用NMR或多副本执行，通过多数表决降低单点软错误对结果的影响；对于进程崩溃或服务失联，可以利用健康探针和控制循环实现自动重启；对于长周期科学计算、遥感处理或模型推理，仅靠重启会造成很高的重复计算成本，因此需要检查点/恢复机制。图中把表决、异常副本隔离和检查点回滚放在一起，说明运行服务层容错并不是单一机制，而是结果可信性和任务连续性的组合。",
    "数据通信层关注的不是单个进程是否能重启，而是关键状态在软错误和弱连接条件下是否会发生不可控偏离。首先，本地关键数据结构，比如路由表、调度队列、任务状态机和安全密钥，需要EDAC、复制、范围检查或控制流检查等机制保护。其次，星间链路断开后，不同副本可能独立更新状态，因此需要CRDT或日志合并来处理可最终一致的数据。最后，DTN消息重放和安全认证可以保证间歇链路中的传输过程可追溯、可重放和可验证。",
    "当故障或资源异常超出单个服务和局部状态同步的处理范围时，就进入系统自适应层。这里关注的不是某个进程能不能重启，而是在电量下降、链路窗口受限或辐射风险升高时，哪些任务必须继续执行，哪些任务可以暂停或降级。图中输入包括电池状态、发电功率、辐射区、链路窗口和任务优先级，调度器综合这些因素后，选择节点、迁移副本，或触发熔断和降级。这里的降级不是简单关闭低优先级服务，而是把有限资源集中到姿轨控、遥测遥控和安全模式等生命线功能上。",
    "第四部分把前面讨论的适配机制和容错机制统一到一个分层参考模型里。最底层是硬件抽象与异构算力虚拟化层，负责把CPU、GPU、FPGA、存储和链路转化为可调度资源视图；第二层是星地与星间协同编排调度层，负责任务部署、迁移和自治控制；第三层是空间服务网格与数据总线层，负责弱连接通信和状态同步；最上层是航天任务应用微服务层，承载遥感处理、目标识别、星间路由和健康管理等任务。这个模型的意义在于明确不同模块的位置和职责边界。",
    "目前文章形成的主要观点有三点。第一，星载云原生的核心不是把所有航天软件都微服务化，而是为可重构载荷、在轨处理和多星协同提供更灵活的软件组织方式。第二，轻量化、自治化和弱连接通信只能解决系统如何运行、如何协同的问题，可靠性仍然需要跨层容错机制支撑。第三，分层参考模型的作用是让轻量运行时、边缘编排、DTN、CRDT、NMR和检查点等机制在统一的软件栈中获得清晰位置。",
    "后续我认为还需要从三条线继续完善。第一是内容逻辑，尤其是第五部分的挑战与展望，需要进一步压实，避免和前面的章节小结重复。第二是配图体系，目前已有演进逻辑图、约束映射图、DTN图、SDFT跨层图、NMR检查点图、能量调度图和分层架构图，后续主要根据期刊版式调整大小与位置。第三是引用支撑，现在已经补充了部分中英文文献，但还可以继续加强星载软件可靠性、软件定义卫星和天基边缘计算方向的中文文献。",
    "最后做一个总结。本文的背景来自太空超算对在轨智能处理、多星协同和弱连接自治的需求；技术主线是空间约束下的轻量运行、资源抽象、自治编排、弱连接通信和跨层容错；最终希望建立的是一个能同时讨论灵活可重构与安全可验证的架构框架。我的汇报到这里结束，感谢各位老师和同学的聆听，欢迎批评指正。",
]


def build_slide_xml(slide, idx):
    shapes = []
    bg = "F7F9FC"
    shapes.append(rect(2, 0, 0, SLIDE_W, SLIDE_H, bg))
    if slide.get("kind") == "cover":
        shapes.append(rect(3, 0, 0, SLIDE_W, 1_200_000, "19324A"))
        shapes.append(textbox(4, 720000, 1_650_000, 11_900_000, 1_500_000, paragraph(slide["title"], 28, True, "19324A")))
        shapes.append(textbox(5, 720000, 3_250_000, 11_000_000, 520_000, paragraph(slide["subtitle"], 17, False, "4B5563")))
        shapes.append(textbox(6, 720000, 5_900_000, 6_400_000, 700_000, paragraph("汇报人：孙硕    日期：2026年6月", 15, False, "4B5563"), fill="FFFFFF", line="D9E2F2", radius=True))
        shapes.append(tag(7, 720000, 4_400_000, "太空超算"))
        shapes.append(tag(8, 3_000_000, 4_400_000, "云原生架构"))
        shapes.append(tag(9, 5_280_000, 4_400_000, "软件定义容错"))
    else:
        shapes.append(title_block(slide["title"], slide.get("subtitle")))
        if "flow" in slide:
            x0, y0 = 640000, 2_300_000
            step_w, step_h, gap = 2_300_000, 1_450_000, 160000
            for i, (name, desc) in enumerate(slide["flow"]):
                x = x0 + i * (step_w + gap)
                shapes.append(textbox(40 + i, x, y0, step_w, step_h, paragraph(name, 15.5, True, "19324A") + paragraph(desc, 11.5, False, "4B5563", align="ctr"), fill="FFFFFF", line="C7D7FE", radius=True))
                if i < len(slide["flow"]) - 1:
                    shapes.append(textbox(60 + i, x + step_w - 40000, y0 + 520000, 220000, 260000, paragraph("→", 20, True, "2F6BFF", align="ctr")))
        elif "image" in slide:
            img_path = os.path.join(ASSET_DIR, slide["image"])
            ix, iy, iw, ih = fit_image(img_path, 520000, 1_580_000, 7_500_000, 4_850_000)
            shapes.append(textbox(30, 420000, 1_480_000, 7_700_000, 5_100_000, "", fill="FFFFFF", line="D9E2F2", radius=True))
            shapes.append(image(31, "rId2", ix, iy, iw, ih))
            shapes.append(bullet_box(32, 8_450_000, 1_550_000, 4_350_000, 5_000_000, "汇报要点", slide["bullets"]))
        elif "cards" in slide:
            shapes.append(bullet_box(30, 600000, 1_600_000, 6_200_000, 5_350_000, "核心判断", slide["bullets"]))
            cards = slide["cards"]
            for i, (name, desc) in enumerate(cards):
                x = 7_250_000 + (i % 2) * 2_450_000
                y = 1_750_000 + (i // 2) * 1_620_000
                shapes.append(textbox(40 + i, x, y, 2_180_000, 1_250_000, paragraph(name, 16, True, "1E4DB7", align="ctr") + paragraph(desc, 11.5, False, "4B5563", align="ctr"), fill="FFFFFF", line="C7D7FE", radius=True))
        else:
            shapes.append(bullet_box(30, 900000, 1_750_000, 11_500_000, 4_900_000, "本页重点", slide["bullets"]))
    shapes.append(textbox(90, 12_300_000, 7_050_000, 600000, 260000, paragraph(str(idx), 9, False, "9CA3AF", align="ctr")))
    sp_tree = "\n".join(shapes)
    return f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sld xmlns:a="{NS_A}" xmlns:r="{NS_R}" xmlns:p="{NS_P}">
  <p:cSld>
    <p:spTree>
      <p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>
      <p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>
      {sp_tree}
    </p:spTree>
  </p:cSld>
  <p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>
</p:sld>'''


def slide_rels(slide):
    rels = ['<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>']
    if "image" in slide:
        rels.append(f'<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="../media/{slide["image"]}"/>')
    return '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">' + "".join(rels) + "</Relationships>"


def presentation_xml():
    ids = []
    for i in range(len(slides)):
        ids.append(f'<p:sldId id="{256 + i}" r:id="rId{2 + i}"/>')
    return f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:presentation xmlns:a="{NS_A}" xmlns:r="{NS_R}" xmlns:p="{NS_P}">
  <p:sldMasterIdLst><p:sldMasterId id="2147483648" r:id="rId1"/></p:sldMasterIdLst>
  <p:sldIdLst>{"".join(ids)}</p:sldIdLst>
  <p:sldSz cx="{SLIDE_W}" cy="{SLIDE_H}" type="wide"/>
  <p:notesSz cx="6858000" cy="9144000"/>
</p:presentation>'''


def presentation_rels():
    rels = ['<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="slideMasters/slideMaster1.xml"/>']
    for i in range(len(slides)):
        rels.append(f'<Relationship Id="rId{2+i}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="slides/slide{i+1}.xml"/>')
    return '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">' + "".join(rels) + "</Relationships>"


def content_types():
    overrides = [
        '<Override PartName="/ppt/presentation.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"/>',
        '<Override PartName="/ppt/slideMasters/slideMaster1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideMaster+xml"/>',
        '<Override PartName="/ppt/slideLayouts/slideLayout1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideLayout+xml"/>',
        '<Override PartName="/ppt/theme/theme1.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/>',
        '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>',
        '<Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>',
    ]
    for i in range(len(slides)):
        overrides.append(f'<Override PartName="/ppt/slides/slide{i+1}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>')
    return '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Default Extension="png" ContentType="image/png"/>' + "".join(overrides) + "</Types>"


MASTER = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sldMaster xmlns:a="{NS_A}" xmlns:r="{NS_R}" xmlns:p="{NS_P}">
  <p:cSld><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr></p:spTree></p:cSld>
  <p:clrMap bg1="lt1" tx1="dk1" bg2="lt2" tx2="dk2" accent1="accent1" accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" hlink="hlink" folHlink="folHlink"/>
  <p:sldLayoutIdLst><p:sldLayoutId id="2147483649" r:id="rId1"/></p:sldLayoutIdLst>
</p:sldMaster>'''

MASTER_RELS = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/><Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="../theme/theme1.xml"/></Relationships>'''

LAYOUT = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sldLayout xmlns:a="{NS_A}" xmlns:r="{NS_R}" xmlns:p="{NS_P}" type="blank" preserve="1">
  <p:cSld name="Blank"><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr></p:spTree></p:cSld>
  <p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>
</p:sldLayout>'''

LAYOUT_RELS = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="../slideMasters/slideMaster1.xml"/></Relationships>'''

THEME = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<a:theme xmlns:a="{NS_A}" name="ReviewTheme"><a:themeElements><a:clrScheme name="Review"><a:dk1><a:srgbClr val="19324A"/></a:dk1><a:lt1><a:srgbClr val="FFFFFF"/></a:lt1><a:dk2><a:srgbClr val="2B2B2B"/></a:dk2><a:lt2><a:srgbClr val="F7F9FC"/></a:lt2><a:accent1><a:srgbClr val="2F6BFF"/></a:accent1><a:accent2><a:srgbClr val="22A699"/></a:accent2><a:accent3><a:srgbClr val="F59E0B"/></a:accent3><a:accent4><a:srgbClr val="7C3AED"/></a:accent4><a:accent5><a:srgbClr val="EF4444"/></a:accent5><a:accent6><a:srgbClr val="64748B"/></a:accent6><a:hlink><a:srgbClr val="2F6BFF"/></a:hlink><a:folHlink><a:srgbClr val="7C3AED"/></a:folHlink></a:clrScheme><a:fontScheme name="ReviewFonts"><a:majorFont><a:latin typeface="Microsoft YaHei"/><a:ea typeface="Microsoft YaHei"/></a:majorFont><a:minorFont><a:latin typeface="Microsoft YaHei"/><a:ea typeface="Microsoft YaHei"/></a:minorFont></a:fontScheme><a:fmtScheme name="ReviewFmt"><a:fillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:fillStyleLst><a:lnStyleLst><a:ln w="9000"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln></a:lnStyleLst><a:effectStyleLst><a:effectStyle><a:effectLst/></a:effectStyle></a:effectStyleLst><a:bgFillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:bgFillStyleLst></a:fmtScheme></a:themeElements></a:theme>'''


def write_pptx():
    with zipfile.ZipFile(PPTX_PATH, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", content_types())
        z.writestr("_rels/.rels", '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="ppt/presentation.xml"/><Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/><Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/></Relationships>')
        now = datetime.utcnow().isoformat() + "Z"
        z.writestr("docProps/core.xml", f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"><dc:title>基于云原生的太空超算软件架构设计与容错机制研究</dc:title><dc:creator>Sun Shuo</dc:creator><cp:lastModifiedBy>Codex</cp:lastModifiedBy><dcterms:created xsi:type="dcterms:W3CDTF">{now}</dcterms:created><dcterms:modified xsi:type="dcterms:W3CDTF">{now}</dcterms:modified></cp:coreProperties>')
        z.writestr("docProps/app.xml", f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties" xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes"><Application>Codex</Application><PresentationFormat>Widescreen</PresentationFormat><Slides>{len(slides)}</Slides></Properties>')
        z.writestr("ppt/presentation.xml", presentation_xml())
        z.writestr("ppt/_rels/presentation.xml.rels", presentation_rels())
        z.writestr("ppt/slideMasters/slideMaster1.xml", MASTER)
        z.writestr("ppt/slideMasters/_rels/slideMaster1.xml.rels", MASTER_RELS)
        z.writestr("ppt/slideLayouts/slideLayout1.xml", LAYOUT)
        z.writestr("ppt/slideLayouts/_rels/slideLayout1.xml.rels", LAYOUT_RELS)
        z.writestr("ppt/theme/theme1.xml", THEME)
        used_images = sorted({s["image"] for s in slides if "image" in s})
        for img in used_images:
            z.write(os.path.join(ASSET_DIR, img), f"ppt/media/{img}")
        for i, slide in enumerate(slides, 1):
            z.writestr(f"ppt/slides/slide{i}.xml", build_slide_xml(slide, i))
            z.writestr(f"ppt/slides/_rels/slide{i}.xml.rels", slide_rels(slide))


def write_markdown():
    with open(SCRIPT_PATH, "w", encoding="utf-8") as f:
        f.write("# 《基于云原生的太空超算软件架构设计与容错机制研究》组会汇报逐页稿\n\n")
        for i, (slide, script) in enumerate(zip(slides, scripts), 1):
            f.write(f"## Slide {i}：{slide['title']}\n\n{script}\n\n")
    with open(PLAN_PATH, "w", encoding="utf-8") as f:
        f.write("# 组会汇报制作思路\n\n")
        f.write("## PPT结构\n\n")
        for i, slide in enumerate(slides, 1):
            f.write(f"- Slide {i}: {slide['title']}\n")
        f.write("\n## 制作原则\n\n")
        f.write("- 按上次组会标准保持15页左右，避免把论文正文直接搬进幻灯片。\n")
        f.write("- 每页只保留2到4个汇报要点，图用于支撑机制关系，演讲稿负责展开逻辑。\n")
        f.write("- 演讲稿与PPT逐页对应，Slide编号、标题和讲述内容一一匹配。\n")
        f.write("- 重点突出本文自己的综述主线，即架构适配、软件定义容错和分层参考模型。\n")


if __name__ == "__main__":
    write_pptx()
    write_markdown()
    print(PPTX_PATH)
    print(SCRIPT_PATH)
    print(PLAN_PATH)
