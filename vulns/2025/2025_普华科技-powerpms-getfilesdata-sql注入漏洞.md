---
title: 普华科技-PowerPMS GetFilesData SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: PowerPMS
published: '2025-07-14 11:28:48'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PmlDIThM-ajKODPFsWVgs08o84iFCxa9awjAMwpOVjNUMQo68CXe6uQ6WFgI1Qr6JVL5uXLdWE2Uowo3ojGuuPTFbB21Xfg7Y9Tr_Rk
references:
- https://mrxn.net/jswz/powerpms-UploadFle-GetFilesData-sqli.html
- https://ddpoc.com/DVB-2025-8773.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://github.com/leyiang12138/-POC-
- https://cn-sec.com/archives/tag/powerpms
- https://mrxn.net/jswz/powerpms-Control-FileBrowserPdf-sqli-2.html
- https://www.gm7.org/archives/32778
- https://ddpoc.com/DVB-2024-6655.html
---

# 普华科技-PowerPMS GetFilesData SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PmlDIThM-ajKODPFsWVgs08o84iFCxa9awjAMwpOVjNUMQo68CXe6uQ6WFgI1Qr6JVL5uXLdWE2Uowo3ojGuuPTFbB21Xfg7Y9Tr_Rk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：PowerPMS
- **收录日期**：2025-07-14 11:28:48
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/powerpms-UploadFle-GetFilesData-sqli.html
- https://ddpoc.com/DVB-2025-8773.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://github.com/leyiang12138/-POC-
- https://cn-sec.com/archives/tag/powerpms
- https://mrxn.net/jswz/powerpms-Control-FileBrowserPdf-sqli-2.html
- https://www.gm7.org/archives/32778
- https://ddpoc.com/DVB-2024-6655.html
