---
title: 多款Emerson Process Management RTUs产品任意文件上传漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: ''
product: Emerson Process Management RTUs
published: '2013-10-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gM_E0-dS3BQHPKZ6hT6PconaGomZf6EejO8kNdrt2OP5I14YklB8M3mkQurYSNFZghjP1PItrT9yRFnw_ZBq5Xr5_vRWgNR0t8MWdZ7CYH9GbiFXjqLA21oX5NDuCA
references:
- https://www.linuxidc.com/Linux/2013-10/91044.htm
- https://www.cisa.gov/news-events/ics-advisories/icsa-13-259-01a
- https://nvd.nist.gov/vuln/detail/CVE-2013-0689
- https://www.linuxidc.com/Linux/2013-10/91000.htm
- https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2013-0689
- https://feedly.com/cve/CVE-2013-0689
- https://www.isssource.com/emerson-patches-rtu-holes/
- https://cve.akaoma.com/vendor/emerson
---

# 多款Emerson Process Management RTUs产品任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gM_E0-dS3BQHPKZ6hT6PconaGomZf6EejO8kNdrt2OP5I14YklB8M3mkQurYSNFZghjP1PItrT9yRFnw_ZBq5Xr5_vRWgNR0t8MWdZ7CYH9GbiFXjqLA21oX5NDuCA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Emerson Process Management RTUs
- **收录日期**：2013-10-03
- **PoC 状态**：Not yet public

## 描述

Emerson Process Management ROC800 RTU是美国艾默生电气（Emerson Electric）公司的远程终端单元产品。该产品包括ROC800、ROC800L、DL8000，具有在控制设备上执行多个PLC（工业环境下数字运算操作电子装置）的功能。 Emerson Process Management中使用了ROC800 RTUs的多款产品中的TFTP服务器中存在安全漏洞。远程攻击者可利用该漏洞上传任意文件，并执行任意代码。以下产品及版本受到影响：ROC800 3.50及之前的版本，DL8000 2.30及之前的版本，ROC800L 1.20及之前的版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.linuxidc.com/Linux/2013-10/91044.htm
- https://www.cisa.gov/news-events/ics-advisories/icsa-13-259-01a
- https://nvd.nist.gov/vuln/detail/CVE-2013-0689
- https://www.linuxidc.com/Linux/2013-10/91000.htm
- https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2013-0689
- https://feedly.com/cve/CVE-2013-0689
- https://www.isssource.com/emerson-patches-rtu-holes/
- https://cve.akaoma.com/vendor/emerson
