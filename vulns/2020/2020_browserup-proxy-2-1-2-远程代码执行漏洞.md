---
title: BrowserUp Proxy <= 2.1.2 远程代码执行漏洞
cve: ''
severity: 严重
type: 其他
vendor: ''
product: BrowserUp Proxy
published: '2020-12-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9yBoRk1-wlzQYjtzLlDalTjgYRCwArOs5U1CL8jVzinu6mUu90WTBiJQe4-rePNsYOyw-1VYLvCHMkJQrtqn3M6V_CEjga6i095cTw
references:
- https://nvd.nist.gov/vuln/detail/CVE-2020-26282
- https://github.com/browserup/browserup-proxy/security/advisories/GHSA-wmfg-55f9-j8hq
- https://securitylab.github.com/advisories/GHSL-2020-213-browserup-proxy-ssti/
- https://github.com/advisories/GHSA-wmfg-55f9-j8hq
---

# BrowserUp Proxy <= 2.1.2 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9yBoRk1-wlzQYjtzLlDalTjgYRCwArOs5U1CL8jVzinu6mUu90WTBiJQe4-rePNsYOyw-1VYLvCHMkJQrtqn3M6V_CEjga6i095cTw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：其他
- **影响产品**：BrowserUp Proxy
- **收录日期**：2020-12-25
- **PoC 状态**：Not yet public

## 描述

Browserup Proxy是美国Browserup公司的一款用于监视，测试和操纵Web应用程序的网络流量和性能的软件。 BrowserUp Proxy 存在注入漏洞，攻击者可利用该漏洞可以注入任意Java EL表达式，从而导致未经身份验证的远程代码执行(RCE)漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2020-26282
- https://github.com/browserup/browserup-proxy/security/advisories/GHSA-wmfg-55f9-j8hq
- https://securitylab.github.com/advisories/GHSL-2020-213-browserup-proxy-ssti/
- https://github.com/advisories/GHSA-wmfg-55f9-j8hq
