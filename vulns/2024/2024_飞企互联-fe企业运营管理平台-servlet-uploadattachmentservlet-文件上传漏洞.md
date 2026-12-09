---
title: 飞企互联-FE企业运营管理平台 /servlet/uploadAttachmentServlet 文件上传漏洞
cve: ''
severity: 高危
type: 文件上传
vendor: 飞企互联
product: 飞企互联FE企业运营管理平台
published: '2024-05-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2GlSOufFs2SCSym7OCef65yEen6pV0ATb7mmiMWJvle4Zt4puvF1qK9leml75JsBncbsLWtEqRyYIOg4ukQ1WvWFOpddy4DdjBpyw08z0wDrPIM2Ad9a9tWYSJkEu90YDy3ws9PIDcy8x_rXYmYErG9C
references:
- https://gobysec.net/updates#Flyrise-FE-Ent-Operation-MP
---

# 飞企互联-FE企业运营管理平台 /servlet/uploadAttachmentServlet 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2GlSOufFs2SCSym7OCef65yEen6pV0ATb7mmiMWJvle4Zt4puvF1qK9leml75JsBncbsLWtEqRyYIOg4ukQ1WvWFOpddy4DdjBpyw08z0wDrPIM2Ad9a9tWYSJkEu90YDy3ws9PIDcy8x_rXYmYErG9C) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传
- **影响产品**：飞企互联FE企业运营管理平台
- **收录日期**：2024-05-24
- **PoC 状态**：Not yet public

## 描述

飞企互联的FE企业运营管理平台是一款集成了OA、ERP、CRM、SCM和PLM等多个功能模块的办公系统。该平台旨在建立高效协同的工作方式，遵循流程自定的模式，以实现公司日常办公、办事、沟通、协作、资源共享和高效的事务处理机制为目标。它支持跨地域、跨公司、跨单位进行异地协同工作，并可以根据企业自身特色来定制各种不同的功能模块，以增加办公系统的效力。文件上传漏洞是一种常见的网络安全问题，它允许攻击者上传恶意文件到服务器。如果服务器没有正确地验证和过滤上传的文件，攻击者可能会利用这种漏洞执行恶意代码，控制服务器或窃取敏感信息。因此，网站和应用程序应该实施严格的文件上传策略，以确保只允许上传安全、可信任的文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Flyrise-FE-Ent-Operation-MP
