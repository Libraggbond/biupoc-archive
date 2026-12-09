---
title: 用友NC /portal/pt/PaWfm/open 文件 proDefPk 参数 SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友NC
published: '2024-06-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fD8zqaRwNf3Nn4hKsBpQS3FjRotnLT8hWuZo_Ivg6ZtncppmLQoxni-qFNg-NNJnKz15_dat8DHsX1WJ5SPKO4Tp_vVeb56FEjSpcxEsz7j9Ndcy8TN70p8ig9acsvnkFw
references:
- https://gobysec.net/updates#YonyouNC
---

# 用友NC /portal/pt/PaWfm/open 文件 proDefPk 参数 SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fD8zqaRwNf3Nn4hKsBpQS3FjRotnLT8hWuZo_Ivg6ZtncppmLQoxni-qFNg-NNJnKz15_dat8DHsX1WJ5SPKO4Tp_vVeb56FEjSpcxEsz7j9Ndcy8TN70p8ig9acsvnkFw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友NC
- **收录日期**：2024-06-07
- **PoC 状态**：Not yet public

## 描述

用友NC是一款企业级ERP软件。作为一种信息化管理工具，用友NC提供了一系列业务管理模块，包括财务会计、采购管理、销售管理、物料管理、生产计划和人力资源管理等，帮助企业实现数字化转型和高效管理。用友NC 6.5版本 /portal/pt/PaWfm/open 接口 proDefPk 参数 存在低sql注入漏洞，攻击者可利用此漏洞获取服务器数据库中的数据，造成信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#YonyouNC
