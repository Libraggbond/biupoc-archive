---
title: KUNBUS Revolution Pi 路径遍历漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: ''
product: KUNBUS Revolution Pi
published: '2025-02-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7wdAZQWStKvXzKyyipgMKFIUiYX9sU8moYBLloCFSePoLsbrj4I0UUw0YotzJyxaEJfsEq0nUE42tTh1WPE80A
references:
- https://nvd.nist.gov/vuln/detail/CVE-2024-8685
- https://www.incibe.es/en/incibe-cert/notices/aviso-sci/multiple-vulnerabilities-kunbus-gmbhs-revolution-pi
- https://www.ioactive.com/wp-content/uploads/2025/05/IOA-SecAdvisory-KUNBUS-Revolution-Pi.pdf
- https://www.pentestpartners.com/security-blog/rces-and-more-in-the-kunbus-gmbh-revolution-pi-plc/
- https://revolutionpi.com/en/support/security-advisories
- https://www.nsfocus.net/vulndb/117807
- https://avd.aliyun.com/detail?id=AVD-2025-32011
- https://revolutionpi.com/de/support/security-advisories/kunbus-2025-0000001
- https://cve.imfht.com/detail/CVE-2025-32011
- https://www.heise.de/en/news/Kunbus-RevolutionPi-CISA-warning-about-security-vulnerabilities-10372387.html
---

# KUNBUS Revolution Pi 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7wdAZQWStKvXzKyyipgMKFIUiYX9sU8moYBLloCFSePoLsbrj4I0UUw0YotzJyxaEJfsEq0nUE42tTh1WPE80A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：KUNBUS Revolution Pi
- **收录日期**：2025-02-12
- **PoC 状态**：Not yet public

## 描述

KUNBUS Revolution Pi是KUNBUS公司的一款基于 Raspberry Pi 的开放式、模块化且经济高效的工业 PC。 KUNBUS Revolution Pi存在路径遍历漏洞，该漏洞源于/pictory/php/getFileList.php页面的dir参数包含一个路径遍历漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2024-8685
- https://www.incibe.es/en/incibe-cert/notices/aviso-sci/multiple-vulnerabilities-kunbus-gmbhs-revolution-pi
- https://www.ioactive.com/wp-content/uploads/2025/05/IOA-SecAdvisory-KUNBUS-Revolution-Pi.pdf
- https://www.pentestpartners.com/security-blog/rces-and-more-in-the-kunbus-gmbh-revolution-pi-plc/
- https://revolutionpi.com/en/support/security-advisories
- https://www.nsfocus.net/vulndb/117807
- https://avd.aliyun.com/detail?id=AVD-2025-32011
- https://revolutionpi.com/de/support/security-advisories/kunbus-2025-0000001
- https://cve.imfht.com/detail/CVE-2025-32011
- https://www.heise.de/en/news/Kunbus-RevolutionPi-CISA-warning-about-security-vulnerabilities-10372387.html
