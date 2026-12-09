---
title: ManageEngine多个产品信息泄露漏洞
cve: ''
severity: 中危
type: Info-Disclosure
vendor: ''
product: Gin
published: '2024-03-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/O9nmAQabYkSUNBUNUjUBgeolE36QawZUVaVwm41mRacp8TEONrlRjXqE01d1NMkeEKw6yrfA24nCnX300rciWVr8YcX5
references:
- https://app.opencve.io/cve/?product=manageengine_assetexplorer&vendor=zohocorp
- https://www.sentinelone.com/vulnerability-database/cve-2022-35403/
- https://www.tenable.com/security/research/tra-2023-35
- https://github.com/advisories/GHSA-2jvx-3h5f-w2j7
- https://thehackernews.com/2023/02/experts-sound-alarm-over-growing.html
- https://www.bleepingcomputer.com/news/security/exploit-released-for-critical-manageengine-rce-bug-patch-now/
- https://www.manageengine.com/security/advisory/CVE/cve-2022-47966.html
- https://www.securityweek.com/wild-exploitation-recent-manageengine-vulnerability-commences/
---

# ManageEngine多个产品信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/O9nmAQabYkSUNBUNUjUBgeolE36QawZUVaVwm41mRacp8TEONrlRjXqE01d1NMkeEKw6yrfA24nCnX300rciWVr8YcX5) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Info-Disclosure
- **影响产品**：Gin
- **收录日期**：2024-03-07
- **PoC 状态**：Not yet public

## 描述

ManageEngine OpManager, Applications Manager及IT360中存在信息泄露漏洞，该漏洞是由于应用程序对发送到FailOverHelperServlet的数据验证不足及对用户名缺少必要认证引起的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://app.opencve.io/cve/?product=manageengine_assetexplorer&vendor=zohocorp
- https://www.sentinelone.com/vulnerability-database/cve-2022-35403/
- https://www.tenable.com/security/research/tra-2023-35
- https://github.com/advisories/GHSA-2jvx-3h5f-w2j7
- https://thehackernews.com/2023/02/experts-sound-alarm-over-growing.html
- https://www.bleepingcomputer.com/news/security/exploit-released-for-critical-manageengine-rce-bug-patch-now/
- https://www.manageengine.com/security/advisory/CVE/cve-2022-47966.html
- https://www.securityweek.com/wild-exploitation-recent-manageengine-vulnerability-commences/
