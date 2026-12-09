---
title: Adobe Shockwave Player未明远程代码执行漏洞
cve: ''
severity: 严重
type: 缓冲区溢出
vendor: adobe
product: Adobe Shockwave Player
published: '2010-05-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/S2VP7kMXyVgibdhgJBTG8SNUmYTSfplDJGXzT2iTjlyKp3du8jJFP3VKILX450hYEJOevjFyeo2nwxTYNMwwSSpfnngMlmzHKTfZ24xwRg
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2010-0842
- https://cve.imfht.com/detail/CVE-2010-1289
- https://www.hkcert.org/tc/security-bulletin/adobe-shockwave-player-remote-code-execution-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2014-0500
- https://helpx.adobe.com/security/products/shockwave/apsb14-06.html
- https://helpx.adobe.com/security/products/shockwave/apsb17-18.html
- https://helpx.adobe.com/security/products/shockwave/apsb19-20.html
- https://www.tenable.com/plugins/nessus/84764
- https://mycert.org.my/portal/advisory?id=MA-253.102010
- https://thehackernews.com/2014/02/Adobe-Shockwave-Player-Critical-Remote-Code-Execution-Vulnerabilities.html
---

# Adobe Shockwave Player未明远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/S2VP7kMXyVgibdhgJBTG8SNUmYTSfplDJGXzT2iTjlyKp3du8jJFP3VKILX450hYEJOevjFyeo2nwxTYNMwwSSpfnngMlmzHKTfZ24xwRg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：缓冲区溢出
- **影响产品**：Adobe Shockwave Player
- **收录日期**：2010-05-14
- **PoC 状态**：Not yet public

## 描述

Adobe Shockwave Player是美国奥多比（Adobe）公司的一款多媒体播放器产品，它能够将Adobe Director（一款多媒体制作软件）制作的应用程序发布到互联网上，安装有Shockwave插件的浏览器可对其进行浏览。 Adobe Shockwave Player存在漏洞，攻击者可以通过未明向量引发拒绝服务(内存破坏)，或可执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2010-0842
- https://cve.imfht.com/detail/CVE-2010-1289
- https://www.hkcert.org/tc/security-bulletin/adobe-shockwave-player-remote-code-execution-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2014-0500
- https://helpx.adobe.com/security/products/shockwave/apsb14-06.html
- https://helpx.adobe.com/security/products/shockwave/apsb17-18.html
- https://helpx.adobe.com/security/products/shockwave/apsb19-20.html
- https://www.tenable.com/plugins/nessus/84764
- https://mycert.org.my/portal/advisory?id=MA-253.102010
- https://thehackernews.com/2014/02/Adobe-Shockwave-Player-Critical-Remote-Code-Execution-Vulnerabilities.html
