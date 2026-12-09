---
title: Rockwell Automation Thinmanager Thinserver 目录遍历漏洞
cve: ''
severity: 高危
type: Dir-traversal
vendor: ''
product: Rockwell Automation Thinmanager Thinserver
published: '2024-02-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/apWLP04cdgR0v2R4GgoLqhPwx_GQFFem65893CZEbaWnE4S9NZyg1L5EGiw38qjVZfRWix_EBfCShtQtLWXleYrsJdGvPhF0qN9tZxXUPapvPg
references:
- https://support.rockwellautomation.com/app/answers/answer_view/a_id/1140160/~/thinmanager%C2%AE-thinserver%E2%84%A2-path-traversal-vulnerability-
- https://support.rockwellautomation.com/app/answers/answer_view/a_id/1138640/~/thinmanager-software-path-traversal-and-denial-of-service-attack-
- https://support.rockwellautomation.com/app/answers/answer_view/a_id/1140471/~/thinmanager%C2%AE-thinserver%E2%84%A2-input-validation-vulnerabilities-
- https://www.tenable.com/plugins/nessus/173822
- https://app.opencve.io/cve/?vendor=rockwellautomation&product=thinmanager_thinserver
- https://support.rockwellautomation.com/app/answers/answer_view/a_id/1138754/~/thinmanager-release-notes-for-13.0-sp2-
- https://support.rockwellautomation.com/app/answers/answer_view/a_id/1138751/~/thinmanager-release-notes-for-12.1-sp6-
- https://support.rockwellautomation.com/app/answers/answer_view/a_id/1151761/~/thinmanager-release-notes-for-11.2-sp8-
- https://www.cve.org/CVERecord?id=CVE-2023-27855
- https://www.cve.org/CVERecord?id=CVE-2023-2915
- https://www.mangancyber.com/rockwell-thinmanager-thinserver-vulnerability/
- https://github.com/advisories/GHSA-j8wc-x537-84cv
- https://github.com/advisories/GHSA-9hjj-m2fc-f62r
---

# Rockwell Automation Thinmanager Thinserver 目录遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/apWLP04cdgR0v2R4GgoLqhPwx_GQFFem65893CZEbaWnE4S9NZyg1L5EGiw38qjVZfRWix_EBfCShtQtLWXleYrsJdGvPhF0qN9tZxXUPapvPg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Dir-traversal
- **影响产品**：Rockwell Automation Thinmanager Thinserver
- **收录日期**：2024-02-29
- **PoC 状态**：Not yet public

## 描述

Rockwell Automation Thinmanager Thinserver存在目录遍历漏洞。此漏洞是由于系统对于接收到的消息校验不正确导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://support.rockwellautomation.com/app/answers/answer_view/a_id/1140160/~/thinmanager%C2%AE-thinserver%E2%84%A2-path-traversal-vulnerability-
- https://support.rockwellautomation.com/app/answers/answer_view/a_id/1138640/~/thinmanager-software-path-traversal-and-denial-of-service-attack-
- https://support.rockwellautomation.com/app/answers/answer_view/a_id/1140471/~/thinmanager%C2%AE-thinserver%E2%84%A2-input-validation-vulnerabilities-
- https://www.tenable.com/plugins/nessus/173822
- https://app.opencve.io/cve/?vendor=rockwellautomation&product=thinmanager_thinserver
- https://support.rockwellautomation.com/app/answers/answer_view/a_id/1138754/~/thinmanager-release-notes-for-13.0-sp2-
- https://support.rockwellautomation.com/app/answers/answer_view/a_id/1138751/~/thinmanager-release-notes-for-12.1-sp6-
- https://support.rockwellautomation.com/app/answers/answer_view/a_id/1151761/~/thinmanager-release-notes-for-11.2-sp8-
- https://www.cve.org/CVERecord?id=CVE-2023-27855
- https://www.cve.org/CVERecord?id=CVE-2023-2915
- https://www.mangancyber.com/rockwell-thinmanager-thinserver-vulnerability/
- https://github.com/advisories/GHSA-j8wc-x537-84cv
- https://github.com/advisories/GHSA-9hjj-m2fc-f62r
