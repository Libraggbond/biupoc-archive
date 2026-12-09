---
title: Cloudlog /index.php/oqrs/get_qsos_grouped SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,AI
vendor: magicbug
product: Cloudlog
published: '2025-04-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/JItoDYh2lmTDnJV6nJn7wu6YCaHsrk2fpGSK-LDcaOpz5jpIqcgELGOeE6XI9u02tgJQp4EXSEMrH72-wnvyMF73ec-UAQvrsl-2yuTYf8wP7S4
references:
- https://www.ddpoc.com/DVB-2025-8983.html
- https://ddpoc.com/DVB-2024-8320.html
- https://www.ddpoc.com/DVB-2024-8602.html
- https://cn-sec.com/archives/3286234.html
- https://cert.kenet.or.ke/cve-2024-48253-cloudlog-oqrsphp-sql-injection-vulnerability
- https://github.com/advisories/GHSA-qxv4-g9hq-r87f
---

# Cloudlog /index.php/oqrs/get_qsos_grouped SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JItoDYh2lmTDnJV6nJn7wu6YCaHsrk2fpGSK-LDcaOpz5jpIqcgELGOeE6XI9u02tgJQp4EXSEMrH72-wnvyMF73ec-UAQvrsl-2yuTYf8wP7S4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,AI
- **影响产品**：Cloudlog
- **收录日期**：2025-04-01
- **PoC 状态**：Not yet public

## 描述

Cloudlog是一个自托管的PHP应用程序，允许您在任何地方记录业余无线电联系人。你所需要的只是一个网络浏览器和活跃的互联网连接。攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-8983.html
- https://ddpoc.com/DVB-2024-8320.html
- https://www.ddpoc.com/DVB-2024-8602.html
- https://cn-sec.com/archives/3286234.html
- https://cert.kenet.or.ke/cve-2024-48253-cloudlog-oqrsphp-sql-injection-vulnerability
- https://github.com/advisories/GHSA-qxv4-g9hq-r87f
