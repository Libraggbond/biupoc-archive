---
title: 孚盟云 /PagePopWindow/MailSpread/ExportExData.aspx SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 孚盟云
product: 孚盟云
published: '2025-11-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fTUfoUvFsVZRDfY-L1uaKXJAqufpt8-Pp_2xNvY1bWI3ayRw0RW_1ov_XzOTAUSlLSpGAo3X6Y2_uFdIUB6Y9YBrRfPgSQDSDoqhXFMfKUCOsrX10neTVFdZpCV_H1axIA
references:
- https://www.gm7.org/archives/22113
- https://zone.ci/secarticles/wx/478240.html
- https://cn-sec.com/archives/4832658.html
- https://www.ddpoc.com/DVB-2025-6797.html
- https://www.wlaqsys.com/archives/12078
- https://cn-sec.com/archives/tag/exportexdata-aspx
---

# 孚盟云 /PagePopWindow/MailSpread/ExportExData.aspx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fTUfoUvFsVZRDfY-L1uaKXJAqufpt8-Pp_2xNvY1bWI3ayRw0RW_1ov_XzOTAUSlLSpGAo3X6Y2_uFdIUB6Y9YBrRfPgSQDSDoqhXFMfKUCOsrX10neTVFdZpCV_H1axIA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：孚盟云
- **收录日期**：2025-11-14
- **PoC 状态**：Not yet public

## 描述

孚盟云是一款企业级管理系统，主要用于客户关系管理和邮件管理等功能。该漏洞存在于/PagePopWindow/MailSpread/ExportExData.aspx接口中，攻击者可以通过构造恶意的SQL语句注入参数fid，从而获取数据库中的敏感信息或执行任意SQL命令，可能导致数据泄露、篡改或系统控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.gm7.org/archives/22113
- https://zone.ci/secarticles/wx/478240.html
- https://cn-sec.com/archives/4832658.html
- https://www.ddpoc.com/DVB-2025-6797.html
- https://www.wlaqsys.com/archives/12078
- https://cn-sec.com/archives/tag/exportexdata-aspx
