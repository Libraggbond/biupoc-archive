---
title: X.Org libXp 多个远程代码执行漏洞
cve: ''
severity: 中危
type: 整数溢出
vendor: ''
product: X.Org libXp
published: '2013-06-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5vE2awYyNC9a-Q63DL7oiIOsc0AapoTCSmCPE1xY4UqbdZnqvObLGvsSy1xHPQVTlkIGtq_-fdMukE0BYDSLW8E8axCa
references:
- https://nvd.nist.gov/vuln/detail/CVE-2013-2062
- https://www.cve.org/CVERecord?id=CVE-2013-2062
- https://access.redhat.com/security/cve/cve-2013-2062
- https://www.debian.org/security/2013/dsa-2685
- https://www.cvedetails.com/product/25261/X-Libxp.html?vendor_id=8216
- https://ubuntu.com/security/cves?package=libxp
- https://github.com/advisories/GHSA-7qvp-gcf7-8pxj
- https://access.redhat.com/security/cve/CVE-2013-2003
---

# X.Org libXp 多个远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5vE2awYyNC9a-Q63DL7oiIOsc0AapoTCSmCPE1xY4UqbdZnqvObLGvsSy1xHPQVTlkIGtq_-fdMukE0BYDSLW8E8axCa) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：整数溢出
- **影响产品**：X.Org libXp
- **收录日期**：2013-06-16
- **PoC 状态**：Not yet public

## 描述

libXp是X.Org基金会运作的一个允许客户端应用程序呈现非显示设备的公共API。 X.org libXp 1.0.1及更早版本中存在多个整数溢出漏洞。具有X servers权限的攻击者可通过与(1) XpGetAttributes, (2) XpGetOneAttribute, (3) XpGetPrinterList以及(4) XpQueryScreens函数有关的向量，利用该漏洞触发内存不足的分配和缓冲区溢出。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2013-2062
- https://www.cve.org/CVERecord?id=CVE-2013-2062
- https://access.redhat.com/security/cve/cve-2013-2062
- https://www.debian.org/security/2013/dsa-2685
- https://www.cvedetails.com/product/25261/X-Libxp.html?vendor_id=8216
- https://ubuntu.com/security/cves?package=libxp
- https://github.com/advisories/GHSA-7qvp-gcf7-8pxj
- https://access.redhat.com/security/cve/CVE-2013-2003
