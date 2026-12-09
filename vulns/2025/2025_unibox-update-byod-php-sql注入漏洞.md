---
title: Unibox update_byod.php SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: Unibox
published: '2025-07-04 10:32:36'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BoD-0Iy2-jNvFB77UzWmdVBruleAeLLhVfKeG9fbXgNe4R0ayYJEnEmxEwh1yNLQq-z2TeQdK5XLTpRTIkFb
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/unibox%E8%B7%AF%E7%94%B1%E5%99%A8/unibox%E8%B7%AF%E7%94%B1%E5%99%A8postprosa%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://www.ddpoc.com/DVB-2024-6265.html
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://github.com/kk12-30/2025hvv
- https://www.exploit-db.com/exploits/51610
- https://medium.com/system-weakness/cve-2023-34635-unibox-3-0-3-1-sql-injection-login-bypass-fc33004e70c0
- https://github.com/advisories/GHSA-5gqg-5mrw-vp9f
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.10
---

# Unibox update_byod.php SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BoD-0Iy2-jNvFB77UzWmdVBruleAeLLhVfKeG9fbXgNe4R0ayYJEnEmxEwh1yNLQq-z2TeQdK5XLTpRTIkFb) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Unibox
- **收录日期**：2025-07-04 10:32:36
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/unibox%E8%B7%AF%E7%94%B1%E5%99%A8/unibox%E8%B7%AF%E7%94%B1%E5%99%A8postprosa%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://www.ddpoc.com/DVB-2024-6265.html
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://github.com/kk12-30/2025hvv
- https://www.exploit-db.com/exploits/51610
- https://medium.com/system-weakness/cve-2023-34635-unibox-3-0-3-1-sql-injection-login-bypass-fc33004e70c0
- https://github.com/advisories/GHSA-5gqg-5mrw-vp9f
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.10
