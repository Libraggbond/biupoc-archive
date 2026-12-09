---
title: SKT LTE SDT-CS3B1 路由器 WebDAV PUT 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: SKT LTE SDT-CS3B1
published: '2023-03-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/tvEFyNdFb494-zUhdkiKbr_a24QTN_OKsQFckcKDv85zbXu1AIkqq4KlrqjJyrnfQFuT6wGgpR4HEMMEAr4x_MBGTWnrk9-UwGwYUpvF1a2EHVHTJDkCyuEH
references:
- https://www.vulncheck.com/advisories/telesquare-skt-lte-router-sdt-cs3b1-webdav-arbitrary-file-upload
- https://nvd.nist.gov/vuln/detail/CVE-2017-20224
- https://www.zeroscience.mk/old2/en/vulnerabilities/ZSL-2017-5446.php
- https://cxsecurity.com/issue/WLB-2017120301
- https://access.redhat.com/security/cve/cve-2017-20224
- https://www.knowsafe.com/ti/info/0/1006565
- https://www.ddpoc.com/poc/DVB-2021-655.html
- https://www.zeroscience.mk/advisories/ZSL-2017-5446.html
---

# SKT LTE SDT-CS3B1 路由器 WebDAV PUT 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tvEFyNdFb494-zUhdkiKbr_a24QTN_OKsQFckcKDv85zbXu1AIkqq4KlrqjJyrnfQFuT6wGgpR4HEMMEAr4x_MBGTWnrk9-UwGwYUpvF1a2EHVHTJDkCyuEH) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：SKT LTE SDT-CS3B1
- **收录日期**：2023-03-22
- **PoC 状态**：Not yet public

## 描述

WebDAV启用目录列表并允许使用危险的HTTP方法：PROPFIND，DELETE，MKCOL，PUT，MOVE，COPY，PROPPATCH，LOCK和UNLOCK。 HTTP PUT方法通常用于上传用户提供的URL上保存在服务器上的数据。攻击者可以将任意可能有恶意的内容放入应用程序中。 根据服务器的配置，这可能会导致服务器（通过上载服务器可执行代码）或其他攻击而受到危害。其他方法可用于删除/移动/覆盖/创建文件并导致拒绝服务方案和/或网络钓鱼攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.vulncheck.com/advisories/telesquare-skt-lte-router-sdt-cs3b1-webdav-arbitrary-file-upload
- https://nvd.nist.gov/vuln/detail/CVE-2017-20224
- https://www.zeroscience.mk/old2/en/vulnerabilities/ZSL-2017-5446.php
- https://cxsecurity.com/issue/WLB-2017120301
- https://access.redhat.com/security/cve/cve-2017-20224
- https://www.knowsafe.com/ti/info/0/1006565
- https://www.ddpoc.com/poc/DVB-2021-655.html
- https://www.zeroscience.mk/advisories/ZSL-2017-5446.html
