---
title: 金山 V9 终端安全系统 get_group_list_cmd sql注入
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 金山V9终端安全系统
published: '2024-07-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/I7K_l999Jgtg_MFX9caFkcnApzWvEzF8pWbCey_QftfPtwqTSTPYZTE_3Lu3yp8E1Hznf-hELBpp_6HDMtBanocSSPJFSzQdGcBwZkvX_vhjiyRf
references:
- https://www.ddpoc.com/DVB-2024-7594.html
---

# 金山 V9 终端安全系统 get_group_list_cmd sql注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/I7K_l999Jgtg_MFX9caFkcnApzWvEzF8pWbCey_QftfPtwqTSTPYZTE_3Lu3yp8E1Hznf-hELBpp_6HDMtBanocSSPJFSzQdGcBwZkvX_vhjiyRf) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：金山V9终端安全系统
- **收录日期**：2024-07-23
- **PoC 状态**：Not yet public

## 描述

金山终端安全系统是一款为企业提供终端防护的安全产品，针对恶意软件、病毒和外部攻击提供防范措施，帮助维护企业数据和网络。该漏洞是由于金山终端安全系统未对用户的输入进行有效的过滤，直接将其拼接进了SQL查询语句中，导致系统出现SQL注入漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-7594.html
