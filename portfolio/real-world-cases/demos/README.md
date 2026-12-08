# Case Study Demo Projects

**日本語版：** [匿名化事例に対応するデモプロジェクト](./README.ja.md)

本目录提供与匿名化实务案例对应的独立演示代码。全部使用虚构数据，不连接真实客户或生产环境。

| 实务案例 | 对应演示 | 技术 |
|---|---|---|
| 多渠道数据连携 | [Java Data Integration](../../java-data-integration/README.md) | Java 17、Spring Boot、JPA、H2 |
| 图片与全景资源同步 | [Media Sync Simulator](./media-sync/README.md) | Python、SHA-256、CSV、批次额度 |
| 批处理数据差异与 CSV 对账 | [CSV Reconciliation Tool](../../csv-reconciliation/README.md) | Python、pandas |
| 既有系统故障与编码兼容 | [Legacy Encoding Diagnostic](./legacy-encoding/README.md) | Python、Unicode、CP932、Shift_JIS |

## 运行与验证

每个子项目均提供独立运行说明和测试命令。请进入对应目录执行命令。

## 重要边界

这些代码是为了展示通用技术方法而独立编写的演示实现，不是实际客户系统的源码，也不表示实际项目采用了完全相同的技术实现。
