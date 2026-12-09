---
title: X.Org libXvMC ‘XvMCGetDRInfo()’函数远程代码执行漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: X.Org libXvMC
published: '2013-06-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zeWiIJnLFfR2X5hHB4pGRmi5FJUgzHPFo2cUzf7akrRY_90aVrhI75w8SiVwTNLCIOkOZWpXNTjgTknaHxkRSOU7WznDsHVlCfRvX1CGnUAUURwhztZ6lqH_
references:
- https://www.cve.org/CVERecord?id=CVE-2013-1999
- https://nvd.nist.gov/vuln/detail/CVE-2013-1999
- https://access.redhat.com/security/cve/cve-2013-1999
- https://cve.imfht.com/detail/CVE-2013-1999
- https://bugzilla.redhat.com/show_bug.cgi?id=960347
- https://lists.opensuse.org/archives/list/updates@lists.opensuse.org/message/XKSRVA3W7TVVZLCT2SHEFFCJGZJNBKM2/
- https://www.openwall.com/lists/oss-security/2013/05/23/3
---

# X.Org libXvMC ‘XvMCGetDRInfo()’函数远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zeWiIJnLFfR2X5hHB4pGRmi5FJUgzHPFo2cUzf7akrRY_90aVrhI75w8SiVwTNLCIOkOZWpXNTjgTknaHxkRSOU7WznDsHVlCfRvX1CGnUAUURwhztZ6lqH_) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：X.Org libXvMC
- **收录日期**：2013-06-16
- **PoC 状态**：Not yet public

## 描述

X.Org libXvMC是X.Org基金会运作的一个X-Video Motion Compensation API专属的基于Xlib的客户端库。 X.org libXvMC 1.0.7以及更早版本中存在缓冲区溢出漏洞。具有X servers权限的攻击者可通过向XvMCGetDRInfo函数发送特制的长度值或索引值，从而利用该漏洞导致拒绝服务（崩溃）亦有可能执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cve.org/CVERecord?id=CVE-2013-1999
- https://nvd.nist.gov/vuln/detail/CVE-2013-1999
- https://access.redhat.com/security/cve/cve-2013-1999
- https://cve.imfht.com/detail/CVE-2013-1999
- https://bugzilla.redhat.com/show_bug.cgi?id=960347
- https://lists.opensuse.org/archives/list/updates@lists.opensuse.org/message/XKSRVA3W7TVVZLCT2SHEFFCJGZJNBKM2/
- https://www.openwall.com/lists/oss-security/2013/05/23/3
