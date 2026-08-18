# NVIDIA Physical AI Stack

## Thesis

NVIDIA 的工业价值主要来自加速计算、仿真、合成数据、机器人开发和模型运行基础设施。它与 Siemens 的工业软件和 OT 积累互补，但不能单独替代传统工厂的数据、控制和治理体系。

```text
Accelerated Computing
        ↓
OpenUSD / Omniverse
        ↓
Isaac Sim / Isaac Lab
        ↓
Synthetic Data and Parallel Evaluation
        ↓
Cosmos World Foundation Models
        ↓
Perception / Policy / Planning
        ↓
Physical System
```

## Important distinctions

- OpenUSD 是场景组合与三维资产描述基础，不是完整工业语义模型。
- Omniverse 提供仿真与协作能力，不等于完整的工厂数字线程。
- Isaac 面向机器人和自主机器开发，不能直接覆盖 MES、SCADA 和遗留 OT 集成。
- 能生成物理合理视频的模型，不自动等于可供安全规划使用的动作条件化 World Model。

## Strengths

- GPU 加速的训练、推理和仿真
- 高保真传感器与机器人仿真
- 合成数据生成
- 并行环境和大规模评估
- Sim-to-Real 工具链
- 面向 Physical AI 的模型和基础设施

## Manufacturing gaps

- 工艺和质量上下文
- PLC/DCS 与安全责任边界
- MES/MOM 和维护流程
- 长生命周期、多厂商遗留设备
- 工业资产语义和变更治理

## Repository adoption

V6 之前只借鉴其架构原则：可重复仿真、场景版本、合成异常、并行评估和模型运行可观测性。OpenUSD、Omniverse 或 Isaac 只有在数值孪生和数据闭环稳定后才作为可选适配层加入。

## Research questions

- 哪些制造异常适合通过仿真生成，哪些必须来自真实过程？
- OpenUSD 场景如何连接 ISA-95、OPC UA 或 AAS 语义？
- 如何验证合成数据不会放大 Sim-to-Real 偏差？
- World Foundation Model 如何被限制在可审计的工业决策流程中？

## Primary starting points

- NVIDIA Cosmos documentation: https://docs.nvidia.com/cosmos/index.html
- Cosmos 3 documentation: https://docs.nvidia.com/cosmos/latest/cosmos3/index.html
- Cosmos-Predict1 research overview: https://research.nvidia.com/labs/dir/cosmos1/
- Physical AI data tools announcement: https://nvidianews.nvidia.com/news/nvidia-announces-major-release-of-cosmos-world-foundation-models-and-physical-ai-data-tools

Last reviewed: 2026-08-19.
