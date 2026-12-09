---
title: FusionAuth 1.10 远程代码执行漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: ''
product: FusionAuth
published: '2024-08-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/b-U4L3G71ZDPPT-3a5iPkPmrDNa2ZXNZ_rpWQ2wiZJgg5h3tZMm1ijTwmpJs3vIvEH-LSNxgeRkN8qBoqcjWoB2TXg
references:
- https://nvd.nist.gov/vuln/detail/CVE-2020-7799
- https://github.com/advisories/GHSA-5649-2hc3-qv28
- https://www.anquanke.com/post/id/198036
- https://www.nsfocus.com.cn/html/2020/39_0129/849.html
- https://blog.nsfocus.net/cve-2020-7799-2/
- https://threatprotect.qualys.com/2020/05/29/fusionauth-remote-code-execution-vulnerabilitycve-2020-7799/
- https://nsfocusglobal.com/fusionauth-remote-code-execution-vulnerability-cve-2020-7799-threat-alert/
- https://cloud.tencent.com/developer/article/1589302
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Apache%20FusionAuth/%EF%BC%88CVE-2020-7799%EF%BC%89%20Apache%20FreeMarker%E6%A8%A1%E6%9D%BFFusionAuth%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
---

# FusionAuth 1.10 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/b-U4L3G71ZDPPT-3a5iPkPmrDNa2ZXNZ_rpWQ2wiZJgg5h3tZMm1ijTwmpJs3vIvEH-LSNxgeRkN8qBoqcjWoB2TXg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：FusionAuth
- **收录日期**：2024-08-07
- **PoC 状态**：Not yet public

## 描述

FusionAuth 1.10存在远程代码执行漏洞，此漏洞是由于对用户输入验证错误导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2020-7799
- https://github.com/advisories/GHSA-5649-2hc3-qv28
- https://www.anquanke.com/post/id/198036
- https://www.nsfocus.com.cn/html/2020/39_0129/849.html
- https://blog.nsfocus.net/cve-2020-7799-2/
- https://threatprotect.qualys.com/2020/05/29/fusionauth-remote-code-execution-vulnerabilitycve-2020-7799/
- https://nsfocusglobal.com/fusionauth-remote-code-execution-vulnerability-cve-2020-7799-threat-alert/
- https://cloud.tencent.com/developer/article/1589302
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Apache%20FusionAuth/%EF%BC%88CVE-2020-7799%EF%BC%89%20Apache%20FreeMarker%E6%A8%A1%E6%9D%BFFusionAuth%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
