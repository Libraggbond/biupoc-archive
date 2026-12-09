---
title: 用友 NC /nc.itf.ses.DataPowerService 文件读取漏洞
cve: ''
severity: 中危
type: 文件读取
vendor: 用友
product: 用友NC
published: '2024-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zLwjNt-d3kNI1AvOOr8O_LEnKQtEbE-mzLRC5IV0GigPeMNbJ79L2rc5nBe3FE0e32-ICzkH-P_WWxy10e8MuVfBOIGAw8Ttcr6Sb7lt0CgD6adj
references:
- https://www.ddpoc.com/DVB-2024-6273.html
- https://deded.de/archives/20f6f4ad-40ad-4298-969b-871532643df3
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-00692
- https://github.com/j2ekim/YonyouNC_Tip
- https://cn-sec.com/archives/2549752.html
- https://www.modb.pro/db/190098
---

# 用友 NC /nc.itf.ses.DataPowerService 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zLwjNt-d3kNI1AvOOr8O_LEnKQtEbE-mzLRC5IV0GigPeMNbJ79L2rc5nBe3FE0e32-ICzkH-P_WWxy10e8MuVfBOIGAw8Ttcr6Sb7lt0CgD6adj) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：文件读取
- **影响产品**：用友NC
- **收录日期**：2024-11-21
- **PoC 状态**：Not yet public

## 描述

用友 NC 是用友网络科技股份有限公司开发的一款大型企业数字化平台。&nbsp;用友 NC /nc.itf.ses.DataPowerService 接口存在XML实体注入漏洞，未经身份验证攻击者可通过该漏洞读取系统重要文件（如数据库配置文件、系统配置文件）、数据库配置文件等等，导致网站处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6273.html
- https://deded.de/archives/20f6f4ad-40ad-4298-969b-871532643df3
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-00692
- https://github.com/j2ekim/YonyouNC_Tip
- https://cn-sec.com/archives/2549752.html
- https://www.modb.pro/db/190098
