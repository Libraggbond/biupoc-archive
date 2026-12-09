---
title: ASP.NET Web API 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: ASP.NET
published: '2024-12-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mCQEh6wYstZo0ZVoujrBgCqxqIU6lBIxRNYvEpHAD8EYS-nGpBHScbEiCqgPzZun93cOVAYO3aiql5fuBMmy5zs_JA
references:
- https://www.secevery.com/toBugInfo?id=1867478284713639937
- https://kudelskisecurity.com/research/persistent-exploitation-of-asp-net-components-fuels-remote-code-execution-attacks
- https://www.microsoft.com/en-us/security/blog/2025/02/06/code-injection-attacks-using-publicly-disclosed-asp-net-machine-keys/
- https://nhimg.org/how-aspnet-machine-keys-triggered-remote-code-execution-attacks
- https://github.com/advisories/GHSA-655q-9gvg-q4cm
- https://redcursor.com.au/exploiting-asp-net-viewstate-misconfigurations-for-remote-code-execution/
- https://www.darkreading.com/remote-workforce/microsoft-public-asp-net-keys-web-server-rce
- https://nvd.nist.gov/vuln/detail/cve-2020-0603
---

# ASP.NET Web API 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mCQEh6wYstZo0ZVoujrBgCqxqIU6lBIxRNYvEpHAD8EYS-nGpBHScbEiCqgPzZun93cOVAYO3aiql5fuBMmy5zs_JA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：ASP.NET
- **收录日期**：2024-12-13
- **PoC 状态**：Not yet public

## 描述

远程代码执行漏洞是指攻击者通过某些漏洞在服务器上执行任意代码，这通常是由于应用程序对外部输入的验证不足或处理不当造成的。攻击者可以利用这个漏洞上传恶意代码或直接通过HTTP请求发送恶意代码，从而控制服务器，进行包括数据窃取、网站篡改、服务器资源滥用等在内的多种恶意行为。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1867478284713639937
- https://kudelskisecurity.com/research/persistent-exploitation-of-asp-net-components-fuels-remote-code-execution-attacks
- https://www.microsoft.com/en-us/security/blog/2025/02/06/code-injection-attacks-using-publicly-disclosed-asp-net-machine-keys/
- https://nhimg.org/how-aspnet-machine-keys-triggered-remote-code-execution-attacks
- https://github.com/advisories/GHSA-655q-9gvg-q4cm
- https://redcursor.com.au/exploiting-asp-net-viewstate-misconfigurations-for-remote-code-execution/
- https://www.darkreading.com/remote-workforce/microsoft-public-asp-net-keys-web-server-rce
- https://nvd.nist.gov/vuln/detail/cve-2020-0603
