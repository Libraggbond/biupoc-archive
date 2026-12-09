---
title: CouchAuth 注入漏洞
cve: ''
severity: 高危
type: 其他
vendor: ''
product: CouchAuth
published: '2025-02-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/x3uj1iY0kq2yEqJ8VCladyhcaNlRKIeK4R2C22y7wzyUzyzcFQJygOVI4gUQ6jg
references:
- https://zone.ci/aliyun/ali_nvd/306824.html
- http://nvd.nist.gov/vuln/detail/CVE-2025-70948
- https://www.sentinelone.com/vulnerability-database/cve-2025-70948/
- https://access.redhat.com/security/cve/cve-2025-70948
- https://github.com/advisories/GHSA-qw8v-34ww-6q9p
- https://www.cve.org/CVERecord?id=CVE-2024-57177
- https://www.miggo.io/vulnerability-database/cve/CVE-2023-39655
- https://gist.github.com/0xHunterr/38aab644874ca9f4646524c5b01cfe5e
---

# CouchAuth 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/x3uj1iY0kq2yEqJ8VCladyhcaNlRKIeK4R2C22y7wzyUzyzcFQJygOVI4gUQ6jg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：CouchAuth
- **收录日期**：2025-02-14
- **PoC 状态**：Not yet public

## 描述

CouchAuth是Perfood开源的一个身份验证API。 CouchAuth 0.21.2及之前版本存在注入漏洞，该漏洞源于NPM包存在主机头注入，允许攻击者通过特制请求触发SSTI，泄露信息或执行命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zone.ci/aliyun/ali_nvd/306824.html
- http://nvd.nist.gov/vuln/detail/CVE-2025-70948
- https://www.sentinelone.com/vulnerability-database/cve-2025-70948/
- https://access.redhat.com/security/cve/cve-2025-70948
- https://github.com/advisories/GHSA-qw8v-34ww-6q9p
- https://www.cve.org/CVERecord?id=CVE-2024-57177
- https://www.miggo.io/vulnerability-database/cve/CVE-2023-39655
- https://gist.github.com/0xHunterr/38aab644874ca9f4646524c5b01cfe5e
