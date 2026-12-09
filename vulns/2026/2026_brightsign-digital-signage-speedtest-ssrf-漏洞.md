---
title: BrightSign Digital Signage /speedtest SSRF 漏洞
cve: ''
severity: 低危
type: SSRF
vendor: ''
product: BrightSign
published: '2026-06-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fxr5eRp9OTGh-Qw_dmj9sd7rJfB4pCAKb9yNhZs0rmYjhdSc69xSomOUq8dRvLg4G16OuTt8h7GQsa7SO_U-OgJ_HKj51Kk
references:
- https://www.exploit-db.com/exploits/48843
- https://www.vulncheck.com/advisories/brightsign-digital-signage-diagnostic-web-server-unauthenticated-ssrf
- https://nvd.nist.gov/vuln/detail/CVE-2020-36884
- https://pentest-tools.com/vulnerabilities-exploits/brightsign-digital-signage-8226-server-side-request-forgery_29358
- https://www.zeroscience.mk/advisories/ZSL-2020-5595.html
- https://github.com/advisories/GHSA-86rv-3v3v-xmw6
- https://github.com/projectdiscovery/nuclei/issues/2626
- https://s4e.io/tools/brightsign-digital-signage-8226-server-side-request-forgery-4181
---

# BrightSign Digital Signage /speedtest SSRF 漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fxr5eRp9OTGh-Qw_dmj9sd7rJfB4pCAKb9yNhZs0rmYjhdSc69xSomOUq8dRvLg4G16OuTt8h7GQsa7SO_U-OgJ_HKj51Kk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：SSRF
- **影响产品**：BrightSign
- **收录日期**：2026-06-12
- **PoC 状态**：Not yet public

## 描述

BrightSign Digital Signage /speedtest SSRF漏洞，未经授权的攻击者可以通过该漏洞发起服务端请求伪造攻击，探测内网资源或访问内网服务，造成内网信息泄露

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/48843
- https://www.vulncheck.com/advisories/brightsign-digital-signage-diagnostic-web-server-unauthenticated-ssrf
- https://nvd.nist.gov/vuln/detail/CVE-2020-36884
- https://pentest-tools.com/vulnerabilities-exploits/brightsign-digital-signage-8226-server-side-request-forgery_29358
- https://www.zeroscience.mk/advisories/ZSL-2020-5595.html
- https://github.com/advisories/GHSA-86rv-3v3v-xmw6
- https://github.com/projectdiscovery/nuclei/issues/2626
- https://s4e.io/tools/brightsign-digital-signage-8226-server-side-request-forgery-4181
