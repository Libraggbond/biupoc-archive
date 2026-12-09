---
title: 飞讯云 WMS /MyDown/MyImportData 前台SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 飞迅WMS
published: '2024-07-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fmRFmA1x4Au2HPFalJe-JhgF7LV-xew0F1vidEsgpscSUrxGRnlbZ5GxusWvZm3d6NIvSTYWJCYEE5vSWGrix4709njlPpeEX_0
references:
- https://www.ddpoc.com/DVB-2024-7628.html
---

# 飞讯云 WMS /MyDown/MyImportData 前台SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fmRFmA1x4Au2HPFalJe-JhgF7LV-xew0F1vidEsgpscSUrxGRnlbZ5GxusWvZm3d6NIvSTYWJCYEE5vSWGrix4709njlPpeEX_0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：飞迅WMS
- **收录日期**：2024-07-25
- **PoC 状态**：Not yet public

## 描述

飞讯云WMS系统是借助条码、移动设备、互联网等技术实现仓库收、发、存等作业流程的自动化、和数字化的信息管理系统，旨在帮助客户解决库存分类管理和实时监控、仓库延迟录入和账务不符、仓储作业效率和作业合规、物料批次管理和库存库龄预警等问题，实现降低内部存货风险，提高企业的资金流转，促进产、销、供与财务端间的有效协同和提升仓库库容率和仓储运作效率的目标。飞讯云WMS系统存在SQL注入，成功利用该漏洞可获取敏感信息，造成远程代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-7628.html
