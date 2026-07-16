### 图1：任务分级下的解耦边界与运行适配逻辑
```mermaid
graph TD
    A[全量星载计算任务] --> B{按任务关键性划分边界}
    
    B -->|高确定性 / 严验证| C[生命线任务]
    C --> C1(姿轨控)
    C --> C2(遥测遥控)
    C --> C3(安全模式切换)
    
    B -->|演化快 / 需更新| D[受控更新任务]
    D --> D1(遥感预处理)
    D --> D2(模型参数更新)
    D --> D3(星间路由策略)
    
    C1 & C2 & C3 --> E((RTEMS / 强耦合裸机环境))
    D1 & D2 & D3 --> F[轻量云原生容器环境]
    
    F --> G[自治编排与低动态调度]
    G --> H[资源视图抽象]
    H --> I((星载异构计算底座 CPU/GPU/FPGA))
    E --> I
    
    style C fill:#f9dede,stroke:#e63946
    style D fill:#d1e8e2,stroke:#2a9d8f
    style F fill:#e2eafc,stroke:#3a86ff
```
```mermaid
graph TD
    %% 顶层：2.1 任务分级下的解耦边界
    subgraph Boundary [2.1 任务分级下的解耦边界]
        direction TB
        A[全量星载任务] --> B{任务关键性判断}
        
        B -->|高确定性/严验证| C[生命线任务]
        C --> C1(姿轨控 / 遥测遥控 / 安全模式)
        
        B -->|状态可隔离/需更新| D[受控更新任务]
        D --> D1(遥感预处理 / 模型推理 / 星间路由)
    end

    %% 运行边界定义
    C -->|传统强耦合部署| E((RTEMS / 裸机环境))
    D -->|【运行边界】服务化封装| F[2.2.1 轻量运行时与低动态部署]

    %% 中层：2.2 空间约束下的运行适配机制
    subgraph Adaptation [2.2 空间约束下的运行适配机制]
        direction TB
        F -.->|约束执行状态| G
        
        %% 2.2.2 资源视图
        G[2.2.2 异构资源抽象与资源视图] -->|【调度边界】提供资源与代价约束| H[2.2.3 自治编排与任务调度]
        
        %% 2.2.3 调度
        H -->|低动态预案化执行| I(任务放置 / 降级 / 迁移)
        
        %% 2.2.4 & 2.2.5 网络通信
        J[2.2.4 动态拓扑服务发现与可达性控制] -.->|判断可见窗口与路由状态| H
        K[2.2.5 弱连接通信与延迟容忍机制 DTN] -.->|保障跨节点/断连时数据流转| I
    end

    %% 底层映射
    G --> L((星载异构计算底座 CPU/GPU/FPGA))
    E --> L

    %% 样式修饰
    style Boundary fill:#f8f9fa,stroke:#ced4da,stroke-width:2px
    style Adaptation fill:#eef2ff,stroke:#a5b4fc,stroke-width:2px
    style C fill:#ffe3e3,stroke:#fa5252
    style D fill:#d3f9d8,stroke:#40c057
    style F fill:#fff,stroke:#74c0fc
    style G fill:#fff,stroke:#74c0fc
    style H fill:#fff,stroke:#74c0fc
    style J fill:#fff,stroke:#74c0fc
    style K fill:#fff,stroke:#74c0fc
```

### 图2：基于 SAL-Platform-BA 的三层微服务架构
```mermaid
graph TB
    subgraph SAL [SAL 卫星适配层 : 屏蔽外部协议与链路差异]
        direction LR
        S1(星地测控链路) --- S2(星间协同链路) --- S3(载荷外部接口)
        S_Auth[鉴权与协议归一化]
        S1 & S2 & S3 --> S_Auth
    end

    subgraph Platform [Platform 通用平台层 : 承载核心业务与调度]
        direction TB
        P_MQTT((MQTT 消息队列总线))
        P1[遥控执行器] <--> P_MQTT
        P2[遥测聚合与告警] <--> P_MQTT
        P3[上注/数传 DTN 缓存] <--> P_MQTT
        P4[星载编排调度器] <--> P_MQTT
    end

    subgraph BA [BA 板级抽象层 : 屏蔽异构硬件驱动差异]
        direction LR
        B_Unified[统一设备访问语义模型]
        B_Unified --> B1(串口驱动) & B2(CAN总线) & B3(设备句柄)
    end

    SAL ==>|标准命令 / 数据对象| Platform
    Platform ==>|统一读写指令| BA
    BA -.->|硬件状态 / 异常码| Platform
    Platform -.->|聚合遥测 / 下行数传| SAL

    style SAL fill:#e9ecef,stroke:#6c757d
    style Platform fill:#fff3cd,stroke:#ffc107
    style BA fill:#e9ecef,stroke:#6c757d
    style P_MQTT fill:#cce5ff,stroke:#004085,shape:cylinder
```
### 图3：典型业务链路跨层流转时序（取代原论文的表格）
```mermaid
sequenceDiagram
    participant Ext as 外部网络 (地面/星间)
    participant SAL as SAL 适配层
    participant Plat as Platform 平台层
    participant BA as BA 硬件层

    Note over Ext, BA: 🔴 1. 遥控链路 (自顶向下，强确认)
    Ext->>SAL: 下发型号定制遥控指令包
    SAL->>Plat: 解析并转化为通用命令对象
    Plat->>Plat: 权限校验 & 进入执行者队列
    Plat->>BA: 转换为底层统一设备调用
    BA-->>Plat: 返回物理设备执行结果
    Plat-->>SAL: 生成执行状态事件
    SAL-->>Ext: 组装确认帧下传

    Note over Ext, BA: 🟢 2. 遥测链路 (自底向上，聚合告警)
    BA->>Plat: 周期性上报硬件状态与底层异常
    Plat->>Plat: 基于 MQTT 聚合、压缩与告警判定
    Plat->>SAL: 推送需下传的遥测流
    SAL->>Ext: 匹配链路可见窗口后下传

    Note over Ext, BA: 🔵 3. 数传与上注链路 (弱连接，延迟容忍)
    Plat->>Plat: 产生大容量遥感数据 / 日志
    Plat->>Plat: 写入 DTN 缓存区并分片
    Plat->>SAL: 提交异步下传任务
    SAL->>Ext: 链路中断时缓存，链路恢复时断点续传
```
### 图4：Daemon 自检恢复与系统降级状态机（fig_daemon_recovery_state_machine）
```mermaid
stateDiagram-v2
    %% 状态机全局定义
    [*] --> L0_常态巡检: 系统启动与基线建立

    L0_常态巡检 --> L1_服务恢复: 探针超时 / 辐射导致进程越界
    L1_服务恢复 --> L0_常态巡检: 原位销毁 & 快照重启成功

    L1_服务恢复 --> L2_数据协同: 连续重启失败 / 宿主节点失联
    L2_数据协同 --> L0_常态巡检: 备用节点接管 / DTN状态重放成功

    L2_数据协同 --> L3_系统降级: 集群大面积失联 / 能源严重告警
    
    L3_系统降级 --> L0_常态巡检: 环境恢复 (如出阴影区) / 资源重组完成
    L3_系统降级 --> [*]: 资源彻底枯竭 (进入极简休眠模式)

    %% L0 巡检状态 (对应：基础支撑层)
    state L0_常态巡检 {
        [*] --> 资源沙箱隔离
        资源沙箱隔离 --> 定时健康探针
        定时健康探针 --> 内存与只读镜像校验
    }
    
    %% L1 服务级恢复 (对应：运行服务层)
    state L1_服务恢复 {
        [*] --> 阻断异常实例扩散
        阻断异常实例扩散 --> 销毁污染容器
        销毁污染容器 --> 基于Checkpoint拉起新实例
    }
    
    %% L2 数据与节点级恢复 (对应：数据通信层)
    state L2_数据协同 {
        [*] --> 触发跨星NMR表决
        触发跨星NMR表决 --> 启用可靠日志比对
        启用可靠日志比对 --> 依赖DTN进行异步状态合并
    }
    
    %% L3 系统级降级 (对应：系统自适应层)
    state L3_系统降级 {
        [*] --> 评估整星能量与可用算力
        评估整星能量与可用算力 --> 挂起/驱逐非关键演化任务
        挂起/驱逐非关键演化任务 --> 算力资源独占保障姿轨控
    }
```

### 图5：星载跨层软件定义容错体系映射图（取代原图3）fig_cross_layer_fault_tolerance
```mermaid
flowchart LR
    %% 节点样式定义 (护眼学术风)
    classDef fault fill:#ffebee,stroke:#c62828,stroke-width:1.5px,color:#b71c1c
    classDef layer fill:#e3f2fd,stroke:#1565c0,stroke-width:1.5px,color:#0d47a1
    classDef mech fill:#f5f5f5,stroke:#616161,stroke-width:1.5px
    classDef goal fill:#e8f5e9,stroke:#2e7d32,stroke-width:1.5px,color:#1b5e20

    %% 故障来源区
    subgraph Faults [一. 空间故障来源]
        direction TB
        F1("辐射软错误 / 位翻转"):::fault
        F2("进程崩溃 / 服务失联"):::fault
        F3("链路骤断 / 状态分叉"):::fault
        F4("能源波动 / 算力受限"):::fault
    end

    %% 容错作用层区
    subgraph Layers [二. 容错作用层级]
        direction TB
        L1["基础支撑层 <br> (运行时与隔离)"]:::layer
        L2["运行服务层 <br> (实例与任务状态)"]:::layer
        L3["数据通信层 <br> (消息与共享数据)"]:::layer
        L4["系统自适应层 <br> (全局资源策略)"]:::layer
    end

    %% 机制区
    subgraph Mechanisms [三. 软件定义机制]
        direction TB
        M1["沙箱隔离 / 只读镜像 / 资源监测"]:::mech
        M2["NMR跨节点表决 / 健康探针 / 快照重启"]:::mech
        M3["EDAC校验 / 可靠日志 / DTN异步重放"]:::mech
        M4["能量感知调度 / 副本收缩 / 优雅降级"]:::mech
    end

    %% 目标区
    subgraph Goals [四. 保障目标]
        direction TB
        G1(["限制状态污染"]):::goal
        G2(["快速隔离恢复"]):::goal
        G3(["状态可追溯可合并"]):::goal
        G4(["保障生命线连续"]):::goal
    end

    %% 主链路连线
    F1 --> L1 --> M1 --> G1
    F2 --> L2 --> M2 --> G2
    F3 --> L3 --> M3 --> G3
    F4 --> L4 --> M4 --> G4

    %% 核心亮点：跨层级联触发线 (体现第四章精髓)
    M1 -. "底层越权预警 <br> 触发实例隔离" .-> M2
    F2 -. "大面积崩溃 <br> 触发系统降级" .-> M4
    M3 -. "提供一致性数据支撑" .-> M2
```
```mermaid
flowchart LR
    %% 全局样式定义 (低饱和度学术护眼配色)
    classDef fault fill:#ffe5e5,stroke:#ff9999,stroke-width:2px,color:#333,rx:5px,ry:5px;
    classDef layer fill:#e5f0ff,stroke:#99c2ff,stroke-width:2px,color:#333,rx:5px,ry:5px;
    classDef mech fill:#fffbe5,stroke:#ffe699,stroke-width:2px,color:#333,rx:5px,ry:5px;
    classDef target fill:#e5ffe5,stroke:#99ff99,stroke-width:2px,color:#333,rx:20px,ry:20px;
    classDef sdfTBox fill:none,stroke:#666,stroke-width:2px,stroke-dasharray: 5 5,color:#333;

    %% 1. 故障模型列
    subgraph Input [故 障 模 型]
        direction TB
        F1["辐射软错误<br>位翻转"]:::fault
        F2["进程崩溃<br>服务失联"]:::fault
        F3["链路骤断<br>状态分叉"]:::fault
        F4["能源波动<br>算力受限"]:::fault
    end

    %% 2 & 3. 软件定义容错核心框架
    subgraph SDFT [软 件 定 义 容 错（SDFT）框 架]
        direction LR
        
        %% 2. 架构分层
        subgraph Layers [架 构 分 层]
            direction TB
            L1["基础支撑层<br>(运行时与隔离)"]:::layer
            L2["运行服务层<br>(实例与任务状态)"]:::layer
            L3["数据通信层<br>(消息与共享数据)"]:::layer
            L4["系统自适应层<br>(全局资源策略)"]:::layer
        end

        %% 3. 具体机制 (填补原图黑盒，精准对齐正文结论)
        subgraph Mechanisms [容 错 机 制]
            direction TB
            M1["状态保护<br>(冗余校验 / 控制流检查)"]:::mech
            M2["服务恢复<br>(Daemon分级 / NMR多副本)"]:::mech
            M3["消息补偿<br>(CRDT状态合并 / DTN转发)"]:::mech
            M4["任务保障<br>(资源动态收缩 / 优雅降级)"]:::mech
        end

        %% 层内映射 (虚线表示内部逻辑承接)
        L1 -.-> M1
        L2 -.-> M2
        L3 -.-> M3
        L4 -.-> M4
    end

    %% 4. 容错目标列
    subgraph Goals [容 错 目 标]
        direction TB
        G1("限制状态污染"):::target
        G2("快速隔离恢复"):::target
        G3("状态可追溯可合并"):::target
        G4("保障生命线连续"):::target
    end

    %% 跨列连线 (水平无交叉映射，与正文完全咬合)
    F1 ==> L1
    F2 ==> L2
    F3 ==> L3
    F4 ==> L4

    M1 ==> G1
    M2 ==> G2
    M3 ==> G3
    M4 ==> G4
    
    %% 如果你需要保留原图左下角那根表示“环境恶化导致级联故障”的红色虚线，
    %% 可以取消下面这行代码的注释（删掉前面的 %% 即可）：
    %% F4 -.-> |"故障级联"| F3

    %% 应用 SDFT 框架虚线框样式
    class SDFT sdfTBox
```