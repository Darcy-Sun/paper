from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

def create_architecture_ppt():
    prs = Presentation()
    
    # 设置幻灯片宽高为 16:9
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    
    # 颜色定义 (深蓝, 青色, 红色告警)
    COLOR_BG = RGBColor(240, 242, 245)
    COLOR_PRIMARY = RGBColor(29, 53, 87)
    COLOR_SECONDARY = RGBColor(69, 123, 157)
    COLOR_ACCENT = RGBColor(230, 57, 70)
    
    # -----------------------------------------
    # Slide 1: 封面
    # -----------------------------------------
    title_slide_layout = prs.slide_layouts[0]
    slide = prs.slides.add_slide(title_slide_layout)
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    title.text = "基于云原生的太空超算软件架构\n插图重构方案"
    subtitle.text = "架构图、泳道图与容错状态机可视化"

    # -----------------------------------------
    # Slide 2: 图1 地空云原生场景与假设对比 (分屏对比图)
    # -----------------------------------------
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    slide.shapes.title.text = "图1: 地面云原生 vs 星载云原生核心假设对比"
    
    # 左侧: 地面云原生
    left_box = slide.shapes.add_shape(
        1, Inches(1), Inches(2), Inches(5), Inches(4) # 1 = MSO_SHAPE.RECTANGLE
    )
    left_box.fill.solid()
    left_box.fill.fore_color.rgb = COLOR_SECONDARY
    left_frame = left_box.text_frame
    left_frame.text = "地面云原生 (Ground Cloud Native)"
    p = left_frame.add_paragraph()
    p.text = "\n• 资源可扩展，供电/散热稳定\n• 高频发布、滚动升级、自动扩缩容\n• 高带宽、低时延、拓扑稳定\n• 持久化存储，一致性机制成熟"
    p.font.size = Pt(20)

    # 右侧: 星载云原生
    right_box = slide.shapes.add_shape(
        1, Inches(7.33), Inches(2), Inches(5), Inches(4)
    )
    right_box.fill.solid()
    right_box.fill.fore_color.rgb = COLOR_PRIMARY
    right_frame = right_box.text_frame
    right_frame.text = "星载云原生 (Space Cloud Native)"
    p2 = right_frame.add_paragraph()
    p2.text = "\n• 固定SWaP预算，能量随轨道变化\n• 窗口化上注，低动态局部更新\n• 链路窗口受限，带宽不对称\n• 本地存储受限，跨星依赖异步"
    p2.font.size = Pt(20)

    # -----------------------------------------
    # Slide 3: 图2 空间约束下的任务解耦与运行适配逻辑 (漏斗/分层图)
    # -----------------------------------------
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    slide.shapes.title.text = "图2: 任务分级下的解耦边界与运行适配"
    
    # 顶部任务层
    slide.shapes.add_shape(1, Inches(2), Inches(1.5), Inches(9), Inches(1)).text = "全量星载任务 (控制、感知、推理、路由...)"
    
    # 分流箭头与边界
    slide.shapes.add_shape(1, Inches(2), Inches(3), Inches(4), Inches(1)).text = "生命线任务\n(强耦合 / 严验证 / 保守更新)"
    slide.shapes.add_shape(1, Inches(7), Inches(3), Inches(4), Inches(1)).text = "演化任务\n(解耦服务化 / 容器化 / 受控更新)"
    
    # 底部平台支撑层
    slide.shapes.add_shape(1, Inches(2), Inches(5), Inches(9), Inches(1.5)).text = "底层适配机制\n(轻量运行时 | 异构资源视图抽象 | 自治调度编排)"

    # -----------------------------------------
    # Slide 4: 图3 基于SAL-Platform-BA的三层微服务架构 (千层饼图)
    # -----------------------------------------
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    slide.shapes.title.text = "图3: SAL-Platform-BA 三层微服务架构"
    
    # SAL Layer
    sal = slide.shapes.add_shape(1, Inches(2), Inches(1.5), Inches(9), Inches(1.2))
    sal.fill.solid()
    sal.fill.fore_color.rgb = RGBColor(168, 218, 220)
    sal.text = "SAL 卫星适配层 (Satellite Adaptation Layer)\n协议解析 | 鉴权校验 | 格式归一化 | 链路选择"
    
    # Platform Layer
    platform = slide.shapes.add_shape(1, Inches(2), Inches(3), Inches(9), Inches(2))
    platform.fill.solid()
    platform.fill.fore_color.rgb = RGBColor(241, 250, 238)
    platform.text = "Platform 通用平台层 (Platform)\n(MQTT 消息总线)\n遥控执行 | 遥测汇聚 | 上注数传管理 | 基础调度"
    
    # BA Layer
    ba = slide.shapes.add_shape(1, Inches(2), Inches(5.3), Inches(9), Inches(1.2))
    ba.fill.solid()
    ba.fill.fore_color.rgb = RGBColor(29, 53, 87)
    ba.text = "BA 板级抽象层 (Board/Bus Abstraction)\n串口 / CAN总线 / 驱动接口统一封装"

    # -----------------------------------------
    # Slide 5: 图4 核心业务流转泳道图
    # -----------------------------------------
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    slide.shapes.title.text = "图4: 典型业务链路跨层流转时序"
    
    lanes = ["外部/天地链路", "SAL 适配层", "Platform 平台层", "BA 硬件层"]
    for i, lane in enumerate(lanes):
        slide.shapes.add_shape(1, Inches(1 + i*2.8), Inches(1.5), Inches(2.5), Inches(0.5)).text = lane
        # 泳道线
        slide.shapes.add_connector(1, Inches(2.25 + i*2.8), Inches(2), Inches(2.25 + i*2.8), Inches(6.5))

    slide.shapes.add_shape(1, Inches(1.5), Inches(2.5), Inches(10.5), Inches(0.6)).text = "🔴 遥控链路: 外部指令 -> SAL归一化 -> Platform排队判权 -> BA执行反馈"
    slide.shapes.add_shape(1, Inches(1.5), Inches(3.5), Inches(10.5), Inches(0.6)).text = "🟢 遥测链路: BA采集状态 -> Platform聚合告警 -> SAL按窗口下发 -> 地面"
    slide.shapes.add_shape(1, Inches(1.5), Inches(4.5), Inches(10.5), Inches(0.6)).text = "🔵 数传链路: 载荷数据生成 -> Platform分片/DTN缓存 -> SAL延迟发送 -> 地面"

    # -----------------------------------------
    # Slide 6: 图5 Daemon自检与分级容错状态机 (阶梯升级)
    # -----------------------------------------
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    slide.shapes.title.text = "图5: Daemon自检机制与异常分级处置"
    
    # 阶梯图构建
    slide.shapes.add_shape(1, Inches(2), Inches(5.5), Inches(9), Inches(1)).text = "Level 0: 常态巡检\n(看门狗喂狗, 心跳监听, 探针检查)"
    slide.shapes.add_shape(1, Inches(3), Inches(4.2), Inches(7), Inches(1)).text = "Level 1: 初级处置\n(容器重启, 清除缓存, 异常计数+1)"
    slide.shapes.add_shape(1, Inches(4), Inches(2.9), Inches(5), Inches(1)).text = "Level 2: 升级处置\n(切换单机备份实例, 回滚历史版本镜像)"
    
    top = slide.shapes.add_shape(1, Inches(5), Inches(1.6), Inches(3), Inches(1))
    top.fill.solid()
    top.fill.fore_color.rgb = COLOR_ACCENT
    top.text = "Level 3: 系统级降级\n(触发遥测告警, 挂起非关键任务)"

    # -----------------------------------------
    # Slide 7: 图6 空间环境SDFT跨层容错联动图
    # -----------------------------------------
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    slide.shapes.title.text = "图6: 软件定义容错 (SDFT) 跨层联动机制"
    
    # 外部威胁注入
    slide.shapes.add_shape(1, Inches(1), Inches(2), Inches(2), Inches(4)).text = "空间约束\n\n单粒子翻转(SEU)\n链路中断\n能量受限"
    
    # 容错三道防线
    slide.shapes.add_shape(1, Inches(3.5), Inches(2), Inches(8), Inches(1.2)).text = "运行服务层容错\n多版本N模冗余(NMR) | Checkpoint/Restart 状态保存 | 探针拉起"
    slide.shapes.add_shape(1, Inches(3.5), Inches(3.4), Inches(8), Inches(1.2)).text = "数据通信层容错\n关键数据结构ECC/控制流保护 | DTN存储转发 | CRDT状态合并"
    slide.shapes.add_shape(1, Inches(3.5), Inches(4.8), Inches(8), Inches(1.2)).text = "系统自适应层\n基于关键性的资源收缩 | 优雅降级 (Graceful Degradation)"

    prs.save("Space_CloudNative_Architecture.pptx")
    print("PPT 生成完毕！文件已保存为: Space_CloudNative_Architecture.pptx")

if __name__ == '__main__':
    create_architecture_ppt()