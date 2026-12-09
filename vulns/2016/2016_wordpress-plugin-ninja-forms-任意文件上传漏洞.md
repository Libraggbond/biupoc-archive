---
title: WordPress Plugin Ninja Forms 任意文件上传漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: wordpress
product: WordPress
published: '2016-05-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/svCfnMI3sMLTHZeb99Kj-S0JKtVXb_ptCKMRxubuGDTrH2LvFfhBCUo3Z-wPI_NgYQvJrLYOuA9O5m5RurZ-ZCNyfhg_4RuUeqhnmqAxgLw
references:
- https://www.wordfence.com/blog/2026/04/50000-wordpress-sites-affected-by-arbitrary-file-upload-vulnerability-in-ninja-forms-file-upload-wordpress-plugin/
- https://nvd.nist.gov/vuln/detail/CVE-2026-0740
- https://www.truesec.com/hub/blog/critical-vulnerability-in-ninja-forms-file-upload-wordpress-plugin-cve-2026-07409
- https://www.wordfence.com/blog/2026/04/attackers-actively-exploiting-critical-vulnerability-in-ninja-forms-file-upload-plugin/
- https://www.cycognito.com/blog/emerging-threat-cve-2026-0740-ninja-forms-file-upload-unauthenticated-rce/
- https://www.bleepingcomputer.com/news/security/hackers-exploit-critical-flaw-in-ninja-forms-wordpress-plugin/
- https://www.sentinelone.com/vulnerability-database/cve-2026-0740/
- https://www.tenable.com/plugins/was/115221
- https://github.com/advisories/GHSA-v8wq-rjpf-669f
- https://avd.aliyun.com/detail?id=AVD-2023-5601
---

# WordPress Plugin Ninja Forms 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/svCfnMI3sMLTHZeb99Kj-S0JKtVXb_ptCKMRxubuGDTrH2LvFfhBCUo3Z-wPI_NgYQvJrLYOuA9O5m5RurZ-ZCNyfhg_4RuUeqhnmqAxgLw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：WordPress
- **收录日期**：2016-05-14
- **PoC 状态**：Not yet public

## 描述

The Ninja Forms plugin before 2.9.42.1 for WordPress allows remote attackers to conduct PHP object injection attacks via crafted serialized values in a POST request.

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.wordfence.com/blog/2026/04/50000-wordpress-sites-affected-by-arbitrary-file-upload-vulnerability-in-ninja-forms-file-upload-wordpress-plugin/
- https://nvd.nist.gov/vuln/detail/CVE-2026-0740
- https://www.truesec.com/hub/blog/critical-vulnerability-in-ninja-forms-file-upload-wordpress-plugin-cve-2026-07409
- https://www.wordfence.com/blog/2026/04/attackers-actively-exploiting-critical-vulnerability-in-ninja-forms-file-upload-plugin/
- https://www.cycognito.com/blog/emerging-threat-cve-2026-0740-ninja-forms-file-upload-unauthenticated-rce/
- https://www.bleepingcomputer.com/news/security/hackers-exploit-critical-flaw-in-ninja-forms-wordpress-plugin/
- https://www.sentinelone.com/vulnerability-database/cve-2026-0740/
- https://www.tenable.com/plugins/was/115221
- https://github.com/advisories/GHSA-v8wq-rjpf-669f
- https://avd.aliyun.com/detail?id=AVD-2023-5601
