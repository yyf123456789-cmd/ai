# Software Engineering Portfolio

中日企业软件开发与系统维护作品集。以 Java、Oracle、Python 为核心，展示企业系统集成、数据库分析和数据处理能力。

> **说明**：本仓库包含独立演示项目，以及经过匿名化和抽象化处理的真实工作类型案例。演示项目使用虚构业务和合成数据；真实案例不包含雇主、客户、生产环境资料、内部源代码或敏感配置。请以各子项目 README 中的实现状态为准。

## Projects

| Project | Stack | Focus |
|---|---|---|
| [Java Data Integration Demo](./portfolio/java-data-integration) / [日本語](./portfolio/java-data-integration/README.ja.md) | Java 17, Spring Boot, H2, Maven | REST API、数据校验、幂等与重复请求保护、自动化测试 |
| [Oracle SQL Tuning Case](./portfolio/oracle-sql-tuning) / [日本語](./portfolio/oracle-sql-tuning/README.ja.md) | Oracle SQL, PL/SQL | 执行计划、索引、统计信息、查询优化分析 |
| [CSV Reconciliation Tool](./portfolio/csv-reconciliation) / [日本語](./portfolio/csv-reconciliation/README.ja.md) | Python 3.11+, pandas | CSV 对账、差异分类、报告导出、单元测试 |
| [Media Sync Simulator](./portfolio/real-world-cases/demos/media-sync) / [日本語](./portfolio/real-world-cases/demos/media-sync/README.ja.md) | Python 3.11+ | SHA-256 文件校验、重复识别、传输额度控制 |
| [Legacy Encoding Diagnostic](./portfolio/real-world-cases/demos/legacy-encoding) / [日本語](./portfolio/real-world-cases/demos/legacy-encoding/README.ja.md) | Python 3.11+ | UTF-8、CP932、Shift_JIS 等编码诊断 |
| [Anonymized Real-World Cases](./portfolio/real-world-cases) / [日本語版](./portfolio/real-world-cases/ja/README.md) | Java、C#、Oracle、SQL、API、Batch | 多渠道数据连携、媒体同步、批处理对账、既有系统故障调查 |

## Case-to-Demo Mapping

[查看案例与演示代码对应关系](./portfolio/real-world-cases/demos/README.md) / [日本語](./portfolio/real-world-cases/demos/README.ja.md)。真实工作案例用于说明参与过的问题类型和分析方法；演示项目则是独立编写的可运行示例，两者不应混为一谈。

## Engineering Focus

- 既有企业系统的功能追加、接口集成与故障调查
- Oracle SQL / PL/SQL 开发及性能分析
- CSV / Excel 数据转换、检查与自动化
- 批处理可靠性：幂等、重试、日志、对账
- 多系统数据流追踪、故障分层定位和跨团队协作
- 日文业务系统维护沟通与技术文档整理

## Repository Structure

```text
portfolio/
  java-data-integration/
  oracle-sql-tuning/
  csv-reconciliation/
  real-world-cases/
    demos/
      media-sync/
      legacy-encoding/
    ja/
```

## Contact

如需委托开发或系统维护，请通过 GitHub Profile 联系。项目需求、范围、交付物及验收条件将在开始开发前明确。

## Disclaimer

本仓库中的代码仅用于技术展示和学习，不构成生产环境部署方案。生产使用前应补充认证授权、密钥管理、审计、监控、备份、容量与安全测试。真实项目案例仅描述通用工作类型和问题解决方法，不代表公开原项目代码或客户内部资料。
