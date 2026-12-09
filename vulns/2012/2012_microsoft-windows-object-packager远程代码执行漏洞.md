---
title: Microsoft Windows Object Packager远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: microsoft
product: Windows
published: '2012-01-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nJvuO54_XVunCaV1BKHoRU1j8quQ_yeciAqzu4AyEYeqJ7CwurJd1UmMcxYPvFZCOUBavWKe9VtdC7rtVb8X9HMpnaoO4G61JVtLDGTBzUCEMF6G
references:
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2012/ms12-002
- https://www.cnblogs.com/mrhonest/p/10907036.html
- https://www.hkcert.org/security-bulletin/microsoft-windows-object-packager-insecure-executable-launching-vulnerability
- https://www.h3c.com/cn/d_201202/737594_30003_0.htm
- https://nvd.nist.gov/vuln/detail/CVE-2012-0009
- https://www.tenable.com/plugins/nessus/57470
- https://recomm.cnblogs.com/blogpost/10907036
---

# Microsoft Windows Object Packager远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nJvuO54_XVunCaV1BKHoRU1j8quQ_yeciAqzu4AyEYeqJ7CwurJd1UmMcxYPvFZCOUBavWKe9VtdC7rtVb8X9HMpnaoO4G61JVtLDGTBzUCEMF6G) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Windows
- **收录日期**：2012-01-11
- **PoC 状态**：Not yet public

## 描述

Microsoft Windows是美国微软（Microsoft）公司发布的一系列操作系统。Object Packager是用来创建可插入到文件中的软件包的工具。 Microsoft Windows Object Packager的注册和使用方式中存在远程代码执行漏洞。攻击者可利用该漏洞诱使用户打开包含远程WebDAV或SMB共享上内嵌打包对象的.pub文件，加载可执行文件packager.exe。成功利用此漏洞的攻击者可完全控制受影响系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2012/ms12-002
- https://www.cnblogs.com/mrhonest/p/10907036.html
- https://www.hkcert.org/security-bulletin/microsoft-windows-object-packager-insecure-executable-launching-vulnerability
- https://www.h3c.com/cn/d_201202/737594_30003_0.htm
- https://nvd.nist.gov/vuln/detail/CVE-2012-0009
- https://www.tenable.com/plugins/nessus/57470
- https://recomm.cnblogs.com/blogpost/10907036
