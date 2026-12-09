---
title: Microsoft .NET Framework参数验证远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: microsoft
product: Microsoft .NET Framework
published: '2012-04-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3RWuBjTujjIfk6FTUX4Emey8qVYbHj8iBZWK38d6l3IIKL3yiQfDFtYB2g-U_i-OG6cLGHfs-lHnj6FZt17_1AEmR2eJPXPNGWPP_ot1Kt9dzXmGplvt
references:
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2012/ms12-025
- https://support.microsoft.com/zh-cn/topic/ms10-077-net-framework-%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-b7958740-5088-480b-967a-6a558b266b2f
- https://www.seqrite.com/zh-CN/blog/cve-2017-8759-net-framework-remote-code-execution-vulnerability/
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2012/ms12-025
- https://nvd.nist.gov/vuln/detail/cve-2017-8759
- https://www.hkcert.org/tc/security-bulletin/microsoft-net-framework-remote-code-execution-vulnerability
- http://zone.ci/vulns/ys/310949.html
- https://avd.aliyun.com/product?prod=.net_framework&page=5
- https://support.microsoft.com/zh-cn/topic/ms14-057-net-framework-%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-2014-%E5%B9%B4-10-%E6%9C%88-14-%E6%97%A5-f818a369-40f6-55f8-a9f9-51ffa1d5ecd6
- https://www.sohu.com/a/193786672_774137
---

# Microsoft .NET Framework参数验证远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3RWuBjTujjIfk6FTUX4Emey8qVYbHj8iBZWK38d6l3IIKL3yiQfDFtYB2g-U_i-OG6cLGHfs-lHnj6FZt17_1AEmR2eJPXPNGWPP_ot1Kt9dzXmGplvt) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Microsoft .NET Framework
- **收录日期**：2012-04-11
- **PoC 状态**：Not yet public

## 描述

Microsoft .NET Framework是美国微软（Microsoft）公司开发的一种全面且一致的编程模型，也是一个用于构建Windows、Windows Store、Windows Phone、Windows Server和Microsoft Azure的应用程序的开发平台。该平台包括C#和Visual Basic编程语言、公共语言运行库和广泛的类库。 Microsoft .NET Framework 1.0 SP3版本、1.1 SP1版本、2.0 SP2版本、3.5版本、3.5.1版本、4版本和4.5版本中存在漏洞，该漏洞源于未正确验证函数参数。远程攻击者可利用该漏洞借助（1）特制XAML浏览器应用程序（也称XBAP）（2）特制ASP.NET应用程序或（3）特制.NET Framework应用程序，执行任意代码。也称“.NET Framework参数验证漏洞”。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2012/ms12-025
- https://support.microsoft.com/zh-cn/topic/ms10-077-net-framework-%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-b7958740-5088-480b-967a-6a558b266b2f
- https://www.seqrite.com/zh-CN/blog/cve-2017-8759-net-framework-remote-code-execution-vulnerability/
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2012/ms12-025
- https://nvd.nist.gov/vuln/detail/cve-2017-8759
- https://www.hkcert.org/tc/security-bulletin/microsoft-net-framework-remote-code-execution-vulnerability
- http://zone.ci/vulns/ys/310949.html
- https://avd.aliyun.com/product?prod=.net_framework&page=5
- https://support.microsoft.com/zh-cn/topic/ms14-057-net-framework-%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-2014-%E5%B9%B4-10-%E6%9C%88-14-%E6%97%A5-f818a369-40f6-55f8-a9f9-51ffa1d5ecd6
- https://www.sohu.com/a/193786672_774137
