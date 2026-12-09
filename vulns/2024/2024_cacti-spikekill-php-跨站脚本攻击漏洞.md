---
title: Cacti spikekill.php 跨站脚本攻击漏洞
cve: ''
severity: 中危
type: XSS
vendor: cacti
product: Cacti
published: '2024-04-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mQQCgJNUnFjRiG6dRrmcz-sX2KAslZPsea4_jrwYFuJFXdx8J20YscXfcPWuZSHr460oFzAnJcQsJQNEJzS17HCUZVi_ccg
references:
- https://github.com/Cacti/cacti/issues/907
- https://avd.aliyun.com/detail?id=AVD-2017-12927
- https://nvd.nist.gov/vuln/detail/CVE-2017-12927
- https://zone.ci/aliyun/ali_nvd/144407.html
- https://seclists.org/oss-sec/2017/q3/328
- https://bugzilla.redhat.com/show_bug.cgi?id=CVE-2017-12927
- https://app.opencve.io/cve/?page=3&vendor=cacti
- https://kenwu0310.wordpress.com/2017/08/21/cacti-1-1-19-released/
- https://docs.cacti.net/Version-Specific-Release-Notes.md
- https://www.tenable.com/plugins/nessus/102548
---

# Cacti spikekill.php 跨站脚本攻击漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mQQCgJNUnFjRiG6dRrmcz-sX2KAslZPsea4_jrwYFuJFXdx8J20YscXfcPWuZSHr460oFzAnJcQsJQNEJzS17HCUZVi_ccg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Cacti
- **收录日期**：2024-04-26
- **PoC 状态**：Not yet public

## 描述

Cacti中存在跨站脚本漏洞。该漏洞是由于spikekill.php未对用户输入的数据做有效的验证导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Cacti/cacti/issues/907
- https://avd.aliyun.com/detail?id=AVD-2017-12927
- https://nvd.nist.gov/vuln/detail/CVE-2017-12927
- https://zone.ci/aliyun/ali_nvd/144407.html
- https://seclists.org/oss-sec/2017/q3/328
- https://bugzilla.redhat.com/show_bug.cgi?id=CVE-2017-12927
- https://app.opencve.io/cve/?page=3&vendor=cacti
- https://kenwu0310.wordpress.com/2017/08/21/cacti-1-1-19-released/
- https://docs.cacti.net/Version-Specific-Release-Notes.md
- https://www.tenable.com/plugins/nessus/102548
