---
title: CareFusion Pyxis SupplyStation 硬编码密码安全绕过漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: ''
product: CareFusion Pyxis SupplyStation
published: '2014-10-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BcDtNGH0HhaHIIO5UK5DFut0WCPEJRbkfEqBILrB3PaEI8QWQFtHyL9TQoWi7pw1PTKhwsZ1Hqv_wNcHSrX9ZrhDRbUghXZfiAcaO_6Pye5oKyzZQ8c
references:
- https://nvd.nist.gov/vuln/detail/CVE-2014-5420
- https://nvd.nist.gov/vuln/detail/CVE-2014-5422
- https://cve.imfht.com/detail/CVE-2014-5420
- https://www.bd.com/en-us/about-bd/cybersecurity/bulletin/bd-pyxis-products-hardcoded-credentials
- https://www.threatquarters.com/cves/CVE-2014-5422
- https://digital.nhs.uk/cyber-alerts/2022/cc-4104
- https://cve.imfht.com/detail/CVE-2022-22766
- https://www.cisa.gov/news-events/ics-medical-advisories/icsma-22-062-01
- https://ics-cert.us-cert.gov/advisories/ICSMA-16-089-01
- https://www.helpnetsecurity.com/2016/03/30/1400-flaws-automated-medical-supply-system/
---

# CareFusion Pyxis SupplyStation 硬编码密码安全绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BcDtNGH0HhaHIIO5UK5DFut0WCPEJRbkfEqBILrB3PaEI8QWQFtHyL9TQoWi7pw1PTKhwsZ1Hqv_wNcHSrX9ZrhDRbUghXZfiAcaO_6Pye5oKyzZQ8c) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：CareFusion Pyxis SupplyStation
- **收录日期**：2014-10-19
- **PoC 状态**：Not yet public

## 描述

CareFusion Pyxis SupplyStation是美国康尔福盛（CareFusion）公司的一套用于医疗行业的自动化供应管理系统。 使用1.0.16之前版本硬件测试工具的CareFusion Pyxis SupplyStation 8.1版本中存在安全漏洞，该漏洞源于程序使用硬编码的服务密码。远程攻击者可利用该漏洞获取访问权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2014-5420
- https://nvd.nist.gov/vuln/detail/CVE-2014-5422
- https://cve.imfht.com/detail/CVE-2014-5420
- https://www.bd.com/en-us/about-bd/cybersecurity/bulletin/bd-pyxis-products-hardcoded-credentials
- https://www.threatquarters.com/cves/CVE-2014-5422
- https://digital.nhs.uk/cyber-alerts/2022/cc-4104
- https://cve.imfht.com/detail/CVE-2022-22766
- https://www.cisa.gov/news-events/ics-medical-advisories/icsma-22-062-01
- https://ics-cert.us-cert.gov/advisories/ICSMA-16-089-01
- https://www.helpnetsecurity.com/2016/03/30/1400-flaws-automated-medical-supply-system/
