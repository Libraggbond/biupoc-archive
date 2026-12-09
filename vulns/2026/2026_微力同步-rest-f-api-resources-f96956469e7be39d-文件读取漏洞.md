---
title: 微力同步 /rest/f/api/resources/f96956469e7be39d 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: 微力同步
published: '2026-01-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vMLyPjcMJOKxVtZlMBBC0z4pM5Fq4mE6n6nU9a7vWorUjl6B_5Bvg0mmjoqFtN4r2vC39dvgkLrLZIl6enL_ILvu_mlMe5l5Fl5B4byzrIPmkb7KguJ8o9kvrHXcOEc
references:
- https://github.com/advisories/GHSA-wghp-x8f8-p2w5
- https://nvd.nist.gov/vuln/detail/CVE-2025-14199
- https://www.cve.org/CVERecord?id=CVE-2025-14199
- https://vuldb.com/?id.334619
- https://access.redhat.com/security/cve/cve-2025-14199
- https://download.csdn.net/blog/column/12934458/156446876
- https://www.vicarius.io/vsociety/vulnerabilities/cve-2025-14197
- https://attackerkb.com/topics/5PsTi9108s/cve-2025-14197
- https://app.opencve.io/cve/?product=verysync&vendor=verysync
---

# 微力同步 /rest/f/api/resources/f96956469e7be39d 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vMLyPjcMJOKxVtZlMBBC0z4pM5Fq4mE6n6nU9a7vWorUjl6B_5Bvg0mmjoqFtN4r2vC39dvgkLrLZIl6enL_ILvu_mlMe5l5Fl5B4byzrIPmkb7KguJ8o9kvrHXcOEc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：微力同步
- **收录日期**：2026-01-09
- **PoC 状态**：Not yet public

## 描述

微力同步（Verysync）是一款文件同步工具，其resources接口存在任意文件读取漏洞。攻击者可以通过构造特定的GET请求，读取服务器上的任意敏感文件（如/etc/passwd），导致服务器敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/advisories/GHSA-wghp-x8f8-p2w5
- https://nvd.nist.gov/vuln/detail/CVE-2025-14199
- https://www.cve.org/CVERecord?id=CVE-2025-14199
- https://vuldb.com/?id.334619
- https://access.redhat.com/security/cve/cve-2025-14199
- https://download.csdn.net/blog/column/12934458/156446876
- https://www.vicarius.io/vsociety/vulnerabilities/cve-2025-14197
- https://attackerkb.com/topics/5PsTi9108s/cve-2025-14197
- https://app.opencve.io/cve/?product=verysync&vendor=verysync
