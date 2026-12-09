---
title: SABnzbd存在未授权信息泄露漏洞
cve: ''
severity: 中危
type: 鉴权绕过
vendor: sabnzbd
product: SABnzbd
published: '2026-04-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FfLX6QhXnHPDPjOJq5PQ8BEGeZ6SW-tAFIZtQesRsJNda742ycznCMdiVEwTsJnXc7CQfT25eT7habpzGojcqKbdfg
references:
- https://pentest-tools.com/vulnerabilities-exploits/sabnzbd-unauthenticated-web-interface-access_29139
- https://sabnzbd.org/wiki/extra/access-denied.html
- https://github.com/sabnzbd/sabnzbd/security/advisories/GHSA-9x87-96gg-33w2
- https://www.reddit.com/r/usenet/comments/mr9qom/beware_of_malware_targeting_unprotected/
- https://nvd.nist.gov/vuln/detail/CVE-2021-29488
- https://github.com/sabnzbd/sabnzbd/issues/2455
- https://cve.imfht.com/detail/CVE-2020-13124
- https://sabnzbd.org/wiki/extra/hostname-check.html
---

# SABnzbd存在未授权信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FfLX6QhXnHPDPjOJq5PQ8BEGeZ6SW-tAFIZtQesRsJNda742ycznCMdiVEwTsJnXc7CQfT25eT7habpzGojcqKbdfg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：鉴权绕过
- **影响产品**：SABnzbd
- **收录日期**：2026-04-08
- **PoC 状态**：Not yet public

## 描述

SABnzbd 服务存在 Web 界面未授权访问漏洞。其配置页面无需登录即可访问，会将 API 密钥、配置文件路径、服务器参数及系统信息泄露给未授权用户。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://pentest-tools.com/vulnerabilities-exploits/sabnzbd-unauthenticated-web-interface-access_29139
- https://sabnzbd.org/wiki/extra/access-denied.html
- https://github.com/sabnzbd/sabnzbd/security/advisories/GHSA-9x87-96gg-33w2
- https://www.reddit.com/r/usenet/comments/mr9qom/beware_of_malware_targeting_unprotected/
- https://nvd.nist.gov/vuln/detail/CVE-2021-29488
- https://github.com/sabnzbd/sabnzbd/issues/2455
- https://cve.imfht.com/detail/CVE-2020-13124
- https://sabnzbd.org/wiki/extra/hostname-check.html
