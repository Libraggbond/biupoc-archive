---
title: 万户OA /defaultroot/modules/govoffice/gov_documentmanager/govdocumentmanager_sendfile_gd.jsp;.js SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,盲注
vendor: 万户
product: 万户OA
published: '2025-11-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/QmYQ3QBFzdUwv4M-uYHD33nYgkbKTLgmDOP7y-i_bPCmRSS2lYUrQNWcRCFFXz-jwfI4t5wVaz4sKnNiXYCZPczavZUyb8IsPcOyOV1MTDRZAbMhPBG2bkoGbkWpHnfiM036DQN2pysle8uAOmYWs6fvxK8tYS7LURM
references:
- https://mrxn.net/jswz/defaultroot-ezOFFICE-govdocumentmanager_sendfile_gd-sqli.html
- https://www.secevery.com/toBugInfo?id=1878757606061555713
---

# 万户OA /defaultroot/modules/govoffice/gov_documentmanager/govdocumentmanager_sendfile_gd.jsp;.js SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QmYQ3QBFzdUwv4M-uYHD33nYgkbKTLgmDOP7y-i_bPCmRSS2lYUrQNWcRCFFXz-jwfI4t5wVaz4sKnNiXYCZPczavZUyb8IsPcOyOV1MTDRZAbMhPBG2bkoGbkWpHnfiM036DQN2pysle8uAOmYWs6fvxK8tYS7LURM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,盲注
- **影响产品**：万户OA
- **收录日期**：2025-11-28
- **PoC 状态**：Not yet public

## 描述

目标Web应用的/defaultroot/modules/govoffice/gov_documentmanager/govdocumentmanager_sendfile_gd.jsp;.js文件存在SQL Server时间盲注漏洞。攻击者可通过构造恶意的sendFileId参数，注入包含WAITFOR DELAY语句的SQL语句，利用响应时间的差异来窃取数据库中的敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/defaultroot-ezOFFICE-govdocumentmanager_sendfile_gd-sqli.html
- https://www.secevery.com/toBugInfo?id=1878757606061555713
