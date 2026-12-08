# Oracle SQL Tuning Case

**日本語版：** [Oracle SQL チューニング事例](./README.ja.md)

**技术栈**：Oracle SQL、PL/SQL、执行计划分析

## Scenario

虚构的订单查询场景：按客户和日期范围查询订单明细，并统计订单金额。目标是展示如何从查询条件、索引设计和执行计划角度开展分析。

## Files

- `schema.sql`：演示表结构与合成数据生成
- `query_before.sql`：初始查询
- `query_after.sql`：改写后的查询及索引建议
- `explain_plan.sql`：执行计划检查命令

## How to use

在独立 Oracle 测试 schema 中执行：

1. `schema.sql`
2. `query_before.sql`
3. `query_after.sql`
4. `explain_plan.sql`

执行前确认当前 schema 可创建表、索引和测试数据。

## Analysis approach

- 先确认过滤条件、连接关系和数据分布
- 使用 `DBMS_XPLAN.DISPLAY_CURSOR` 查看实际执行计划
- 对比估算行数与实际行数
- 检查索引选择性、统计信息和隐式类型转换
- 以真实测试结果判断优化是否有效

## Important

本案例不预设或虚构性能提升比例。实际效果依赖 Oracle 版本、数据量、统计信息、执行计划和硬件环境；应在目标环境中测量后再报告。
