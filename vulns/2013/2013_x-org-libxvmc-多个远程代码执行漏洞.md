---
title: X.Org libXvMC 多个远程代码执行漏洞
cve: ''
severity: 中危
type: 整数溢出
vendor: ''
product: X.Org libXvMC
published: '2013-06-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/tOeDuolrsqH2uLPZiuryd5-huuhM6aH1nMM32Ew2swkqrplkFtvIkVQoASwNQAl5hw3JjICokiQMHOgu2IRrhtYCbItY_10
references:
- https://avd.aliyun.com/detail?id=AVD-2013-1990
- https://nvd.nist.gov/vuln/detail/CVE-2013-1990
- https://www.cve.org/CVERecord?id=CVE-2013-1990
- https://www.debian.org/security/dsa-2675
- https://access.redhat.com/security/cve/cve-2013-1999
- https://www.cvedetails.com/version/1598447/X.org-Libxvmc-1.0.6.html
- https://www.tenablecloud.cn/plugins/nessus/79560
- https://cxsecurity.com/cveproduct/7864/22500/libxvmc/
- https://ubuntu.com/security/cve?q=&package=libxv
- https://www.x.org/wiki/Development/Security/
---

# X.Org libXvMC 多个远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tOeDuolrsqH2uLPZiuryd5-huuhM6aH1nMM32Ew2swkqrplkFtvIkVQoASwNQAl5hw3JjICokiQMHOgu2IRrhtYCbItY_10) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：整数溢出
- **影响产品**：X.Org libXvMC
- **收录日期**：2013-06-16
- **PoC 状态**：Not yet public

## 描述

X.Org libXvMC是X.Org基金会运作的一个X-Video Motion Compensation API专属的基于Xlib的客户端库。 X.org libXvMC 1.0.7及更早版本中存在多个整数溢出漏洞。具有X servers权限的攻击者可通过与XvMCListSurfaceTypes和XvMCListSubpictureTypes函数有关的向量，利用该漏洞触发内存不足的分配和缓冲区溢出。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2013-1990
- https://nvd.nist.gov/vuln/detail/CVE-2013-1990
- https://www.cve.org/CVERecord?id=CVE-2013-1990
- https://www.debian.org/security/dsa-2675
- https://access.redhat.com/security/cve/cve-2013-1999
- https://www.cvedetails.com/version/1598447/X.org-Libxvmc-1.0.6.html
- https://www.tenablecloud.cn/plugins/nessus/79560
- https://cxsecurity.com/cveproduct/7864/22500/libxvmc/
- https://ubuntu.com/security/cve?q=&package=libxv
- https://www.x.org/wiki/Development/Security/
