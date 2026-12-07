# 文献分享汇总

> 每次组会汇报的文献按时间倒序记录在此。新增条目请在最上方插入一行，字段顺序保持不变。
> 本文件是唯一数据源，网页 `index.html` 会自动读取并渲染。

| 日期 | 汇报人 | 标题 | 期刊 | 年份 | 类型 | 核心结论 | 启发 | 链接 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-12-14 | 测试账号 | Automated ingestion test | Test Journal | 2026 | 实验 | 这是一条用于验证自动收录流程的测试数据。 | 验证完成后会被删除。 | https://doi.org/10.1000/test |
| 2026-12-07 | 示例·张三 | Attention Is All You Need | NeurIPS | 2017 | 方法学 | 提出纯注意力架构 Transformer，去掉循环与卷积结构，训练并行度显著提升，成为后续大规模预训练模型的基础骨架。 | 若组内涉及序列建模任务，可作为 baseline 的直接替代方案；注意其长序列复杂度为平方级。 | https://arxiv.org/abs/1706.03762 |
| 2026-11-30 | 示例·李四 | Highly accurate protein structure prediction with AlphaFold | Nature | 2021 | 方法学 | 以端到端深度学习从氨基酸序列预测蛋白质三维结构，精度接近实验方法，解决了结构生物学长期难题。 | 组内若有结构相关分析，可考虑直接调用公开模型而非从头训练。 | https://doi.org/10.1038/s41586-021-03819-2 |
| 2026-11-23 | 示例·王五 | A foundation model for generalizable disease detection from retinal images | Nature | 2023 | 实验 | 在超百万张眼底图像上预训练视觉基础模型，在多种疾病检测任务上展现强泛化能力，少量标注即可迁移。 | 提示我们小样本场景可优先考虑预训练表征，而非扩充标注。 | https://doi.org/10.1038/s41586-023-06555-x |
