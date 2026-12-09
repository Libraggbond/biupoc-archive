---
title: 金和OA /c6/JHSoft.Web.Appraise/DealXml.aspx/ XML 外部实体注入漏洞
cve: ''
severity: 高危
type: XML外部实体注入,HW-2025
vendor: 金和
product: 金和OA
published: '2025-07-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/lWVvCY3CbW8YA7pAOgcqp1py-wK7OMSl49f1GcUv_YITzSjIS1aqePtRW5aBuxyhfNBbwP_x5pLXu18LI_4BqQM6m-W0ZS5WiXajHYuBwwWhFcAJc6PblTa6g_P_pdvbffRnR4tC
references:
- https://mrxn.net/jswz/jhsoft-DealXml-xxe.html
- https://ddpoc.com/DVB-2025-9729.html
- https://mrxn.net/tag/XXE
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://cn-sec.com/archives/4298238.html
---

# 金和OA /c6/JHSoft.Web.Appraise/DealXml.aspx/ XML 外部实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lWVvCY3CbW8YA7pAOgcqp1py-wK7OMSl49f1GcUv_YITzSjIS1aqePtRW5aBuxyhfNBbwP_x5pLXu18LI_4BqQM6m-W0ZS5WiXajHYuBwwWhFcAJc6PblTa6g_P_pdvbffRnR4tC) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XML外部实体注入,HW-2025
- **影响产品**：金和OA
- **收录日期**：2025-07-23
- **PoC 状态**：Not yet public

## 描述

金和OA协同管理平台是一款广泛应用于企业和组织的协同办公软件，提供高效的办公自动化解决方案。金和OA的 /c6/JHSoft.Web.Appraise/DealXml.aspx 接口存在XML外部实体注入（XXE）漏洞，攻击者可以通过构造恶意的XML数据，利用该漏洞读取服务器上的敏感文件或执行其他恶意操作，可能导致信息泄露或系统被进一步攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/jhsoft-DealXml-xxe.html
- https://ddpoc.com/DVB-2025-9729.html
- https://mrxn.net/tag/XXE
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://cn-sec.com/archives/4298238.html
