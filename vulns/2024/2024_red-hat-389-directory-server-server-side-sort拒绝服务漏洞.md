---
title: Red Hat 389 Directory Server Server-Side-Sort拒绝服务漏洞
cve: ''
severity: 中危
type: Dos
vendor: ''
product: Red Hat
published: '2024-06-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qrxufWqfw7fQVIlgAHSXgAGp37HJ8NuBo6QORtTSGF9edL2E7RCfU55-6xYhYvme1B_J2TfXHszpsOhGEwXhc0McDN-s8TIlq9nPkmKTX9ZvSKg
references:
- https://access.redhat.com/errata/RHSA-2018:3127
- https://access.redhat.com/security/cve/cve-2018-10935
- https://bugzilla.redhat.com/show_bug.cgi?id=1613606
- https://nvd.nist.gov/vuln/detail/cve-2018-10935
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.LDAP:REDHAT-DIRSRV-DOS.html
- https://alas.aws.amazon.com/ALAS-2018-1094.html
- https://www.tenable.com/plugins/nessus/118401
- https://cve.yack.one/products/redhat:389-directory-server
- https://www.fortiguard.com/encyclopedia/ips/46972
- https://software.sonicwall.com/applications/ips/index.asp?ev=sig&sigid=13624
---

# Red Hat 389 Directory Server Server-Side-Sort拒绝服务漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qrxufWqfw7fQVIlgAHSXgAGp37HJ8NuBo6QORtTSGF9edL2E7RCfU55-6xYhYvme1B_J2TfXHszpsOhGEwXhc0McDN-s8TIlq9nPkmKTX9ZvSKg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Dos
- **影响产品**：Red Hat
- **收录日期**：2024-06-21
- **PoC 状态**：Not yet public

## 描述

389 Directory Server存在拒绝服务漏洞。该漏洞是由对指定服务器端排序扩展的LDAP搜索查询的处理不当所造成的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://access.redhat.com/errata/RHSA-2018:3127
- https://access.redhat.com/security/cve/cve-2018-10935
- https://bugzilla.redhat.com/show_bug.cgi?id=1613606
- https://nvd.nist.gov/vuln/detail/cve-2018-10935
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.LDAP:REDHAT-DIRSRV-DOS.html
- https://alas.aws.amazon.com/ALAS-2018-1094.html
- https://www.tenable.com/plugins/nessus/118401
- https://cve.yack.one/products/redhat:389-directory-server
- https://www.fortiguard.com/encyclopedia/ips/46972
- https://software.sonicwall.com/applications/ips/index.asp?ev=sig&sigid=13624
