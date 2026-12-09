---
title: X.Org libXcursor ‘_XcursorFileHeaderCreate()’函数远程代码执行漏洞
cve: ''
severity: 中危
type: 整数溢出
vendor: ''
product: X.Org libXcursor
published: '2013-06-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4S7Rl3NvZABrmoavEMQLvE4Hkqc0Z3OeGWFqDsD_QAukjNSvlJ2zDTeik_8IxUqWGqALEx8kQXnVIU5LwP6s6IjzQLpelTFl32vK1i7elve-oPUX2ZKzc4dokAwJQ7jMNb1vKC8
references:
- https://nvd.nist.gov/vuln/detail/CVE-2013-2003
- https://www.cvedetails.com/cve/CVE-2013-2003/
- https://access.redhat.com/security/cve/CVE-2013-2003
- https://lists.x.org/archives/xorg-announce/2013-May/002229.html
- https://avd.aliyun.com/detail?id=AVD-2013-2003
- https://www.cnvd.org.cn/patchInfo/show/34331
- https://bugzilla.redhat.com/show_bug.cgi?id=959077
- https://github.com/advisories/GHSA-m53r-v9v7-fx9r
---

# X.Org libXcursor ‘_XcursorFileHeaderCreate()’函数远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4S7Rl3NvZABrmoavEMQLvE4Hkqc0Z3OeGWFqDsD_QAukjNSvlJ2zDTeik_8IxUqWGqALEx8kQXnVIU5LwP6s6IjzQLpelTFl32vK1i7elve-oPUX2ZKzc4dokAwJQ7jMNb1vKC8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：整数溢出
- **影响产品**：X.Org libXcursor
- **收录日期**：2013-06-16
- **PoC 状态**：Not yet public

## 描述

libXcursor是X.Org基金会运作的一个X窗口系统光标管理库。 X.org libXcursor 1.1.13及更早版本中存在漏洞。具有X servers权限的攻击者可通过与_XcursorFileHeaderCreate有关的向量，利用该漏洞触发内存不足的分配和缓冲区溢出。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2013-2003
- https://www.cvedetails.com/cve/CVE-2013-2003/
- https://access.redhat.com/security/cve/CVE-2013-2003
- https://lists.x.org/archives/xorg-announce/2013-May/002229.html
- https://avd.aliyun.com/detail?id=AVD-2013-2003
- https://www.cnvd.org.cn/patchInfo/show/34331
- https://bugzilla.redhat.com/show_bug.cgi?id=959077
- https://github.com/advisories/GHSA-m53r-v9v7-fx9r
