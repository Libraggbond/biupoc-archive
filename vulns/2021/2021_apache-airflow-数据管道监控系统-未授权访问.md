---
title: Apache Airflow 数据管道监控系统-未授权访问
cve: ''
severity: 高危
type: 认证绕过/未认证
vendor: apache
product: Apache Airflow
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Gd10vEiD6RdAJwSkiDUbCDLB0KwqA3V88_mJNuLW9wqHkNlPvLyGCd_pVTVzNEWDk-O9C36LWCUcZcpgwV7R2C5gmBflmy6Xn_eCFkXlQAaj3g
references:
- https://www.ddpoc.com/DVB-2021-64.html
---

# Apache Airflow 数据管道监控系统-未授权访问

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Gd10vEiD6RdAJwSkiDUbCDLB0KwqA3V88_mJNuLW9wqHkNlPvLyGCd_pVTVzNEWDk-O9C36LWCUcZcpgwV7R2C5gmBflmy6Xn_eCFkXlQAaj3g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：Apache Airflow
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Apache Airflow 数据管道监控系统 【漏洞描述】 Airflow允许工作流开发人员轻松创建、维护和周期性地调度运行工作流（即有向无环图或成为DAGs）的工具。在Airbnb中，这些工作流包括了如数据存储、增长分析、Email发送、A/B测试等等这些跨越多部门的用例。这个平台拥有和Hive、Presto、MySQL、HDFS、Postgres和S3交互的能力，并且提供了钩子使得系统拥有很好地扩展性。除了一个命令行界面，该工具还提供了一个基于Web的用户界面让您可以可视化管道的依赖关系、监控进度、触发任务等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-64.html
