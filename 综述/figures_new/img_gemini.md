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
### 图4：Daemon 自检恢复与系统降级状态机
```mermaid
stateDiagram-v2
    [*] --> L0_Normal: 系统启动

    L0_Normal --> L1_Primary: 捕获异常退出 / 探针失败
    L1_Primary --> L0_Normal: 容器重启成功
    L1_Primary --> L2_Escalate: 连续重启失败 / 接口频繁超时
    
    L2_Escalate --> L0_Normal: 切换备份实例 / 版本回滚成功
    L2_Escalate --> L3_System: 备份失效 / BA访问持续异常
    
    L3_System --> L0_Normal: 环境恢复 / 任务重组完成
    L3_System --> [*]: 资源彻底枯竭，进入极简安全模式

    state L0_Normal {
        [*] --> 巡检守护
        巡检守护 --> 看门狗喂狗
        看门狗喂狗 --> 监听心跳与探针
    }
    
    state L1_Primary {
        [*] --> 记录错误计数
        记录错误计数 --> 容器级重启
        容器级重启 --> 暂停新请求接入
    }
    
    state L2_Escalate {
        [*] --> 启用单机备份实例
        启用单机备份实例 --> 回滚至历史稳定镜像
    }
    
    state L3_System {
        [*] --> 触发遥测严重告警
        触发遥测严重告警 --> 挂起非关键演化任务 (优雅降级)
        挂起非关键演化任务 (优雅降级) --> 算力集中保障生命线
    }
```