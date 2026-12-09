---
title: Mozilla Firefox、Firefox ESR和Thunderbird 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: ''
product: Mozilla Firefox、Firefox ESR和Thunderbird
published: '2018-06-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/aCzYHDhOSJVwsi2kXcLKU08td_yTSmvkSKCgQB8WFl-yoL-c59gSd9REeKQAtYeV0-pnlFC7wpa4wRq8bJDfnskd1qL3rreZsmC2tPShwnmTK-sjsksmy1Q
references:
- https://www.cisecurity.org/advisory/multiple-vulnerabilities-in-mozilla-products-could-allow-for-arbitrary-code-execution_2026-038
- https://www.hkcert.org/security-bulletin/mozilla-products-multiple-vulnerabilities_20260220
- https://www.sentinelone.com/vulnerability-database/cve-2026-0892/
- https://nvd.nist.gov/vuln/detail/cve-2024-9680
- https://www.mozilla.org/en-US/security/advisories/mfsa2025-10/
- https://www.threatlocker.com/blog/firefox-remote-code-execution
- https://www.mozilla.org/en-US/security/known-vulnerabilities/thunderbird/
- https://www.sentinelone.com/vulnerability-database/cve-2025-11713/
- https://www.cnvd.org.cn/flaw/show/CNVD-2026-19988
- https://www.mozilla.org/en-US/security/known-vulnerabilities/firefox-esr/
---

# Mozilla Firefox、Firefox ESR和Thunderbird 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aCzYHDhOSJVwsi2kXcLKU08td_yTSmvkSKCgQB8WFl-yoL-c59gSd9REeKQAtYeV0-pnlFC7wpa4wRq8bJDfnskd1qL3rreZsmC2tPShwnmTK-sjsksmy1Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Mozilla Firefox、Firefox ESR和Thunderbird
- **收录日期**：2018-06-12
- **PoC 状态**：Not yet public

## 描述

Mozilla Firefox、Firefox ESR和Thunderbird都是由美国Mozilla基金会开发的产品。Firefox是一款开源Web浏览器，Firefox ESR是Firefox的一个延长支持版本。Thunderbird是从Mozilla Application Suite中独立出来的一套电子邮件客户端软件。 Mozilla Firefox 50.0.2之前的版本、Firefox ESR 45.5.1之前的版本和Thunderbird 45.5.1之前的版本中存在远程代码执行漏洞。攻击者可利用该漏洞在用户运行的受影响应用程序上下文中执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cisecurity.org/advisory/multiple-vulnerabilities-in-mozilla-products-could-allow-for-arbitrary-code-execution_2026-038
- https://www.hkcert.org/security-bulletin/mozilla-products-multiple-vulnerabilities_20260220
- https://www.sentinelone.com/vulnerability-database/cve-2026-0892/
- https://nvd.nist.gov/vuln/detail/cve-2024-9680
- https://www.mozilla.org/en-US/security/advisories/mfsa2025-10/
- https://www.threatlocker.com/blog/firefox-remote-code-execution
- https://www.mozilla.org/en-US/security/known-vulnerabilities/thunderbird/
- https://www.sentinelone.com/vulnerability-database/cve-2025-11713/
- https://www.cnvd.org.cn/flaw/show/CNVD-2026-19988
- https://www.mozilla.org/en-US/security/known-vulnerabilities/firefox-esr/
