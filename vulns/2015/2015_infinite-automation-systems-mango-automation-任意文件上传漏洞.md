---
title: Infinite Automation Systems Mango Automation 任意文件上传漏洞
cve: ''
severity: 中危
type: 其他
vendor: ''
product: Infinite Automation Systems Mango Automation
published: '2015-10-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Kf6wB2ONkTJwtsTMT3VlOEIjVi068_pVC4tvpg7NcxVnFUQZam130iUqvR2edQUTFQU0tFqD6f2_JDLHzpXIHuqJH1-VUkHZEjD5LtgFJaYN_XFGPw
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2015-07173
- https://ssd-disclosure.com/ssd-advisory-infinite-automation-systems-mango-cross-site-scripting-and-arbitrary-file-upload/
- https://nvd.nist.gov/vuln/detail/CVE-2015-7904
- https://www.exploit-db.com/exploits/38338
- https://www.zeroscience.mk/advisories/ZSL-2015-5262.html
- https://www.exploit-db.com/exploits/42698
- https://strobes.co/vi/cve/CVE-2015-7904/
- https://www.cvedetails.com/cve/CVE-2015-7900/
- https://cxsecurity.com/issue/WLB-2015090187
- https://www.securityweek.com/infinite-automation-patches-flaws-scadahmi-product/
---

# Infinite Automation Systems Mango Automation 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Kf6wB2ONkTJwtsTMT3VlOEIjVi068_pVC4tvpg7NcxVnFUQZam130iUqvR2edQUTFQU0tFqD6f2_JDLHzpXIHuqJH1-VUkHZEjD5LtgFJaYN_XFGPw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：Infinite Automation Systems Mango Automation
- **收录日期**：2015-10-28
- **PoC 状态**：Not yet public

## 描述

Infinite Automation Systems Mango Automation是美国Infinite Automation Systems公司的一套开源的基于Web的SCADA（数据采集与监视控制）、HMI和自动化软件。该软件可对传感器、PLC、数据库中的数据提供实时记录、生成日志和报告、发送警报等功能。 Infinite Automation Systems Mango Automation中存在任意文件上传漏洞，该漏洞源于程序没有正确验证上传的图像文件。远程攻击者可利用该漏洞执行任意JSP代码。以下版本受到影响：Infinite Automation Systems Mango Automation 2.5.0版本，2.5.5版本，2.6.0版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2015-07173
- https://ssd-disclosure.com/ssd-advisory-infinite-automation-systems-mango-cross-site-scripting-and-arbitrary-file-upload/
- https://nvd.nist.gov/vuln/detail/CVE-2015-7904
- https://www.exploit-db.com/exploits/38338
- https://www.zeroscience.mk/advisories/ZSL-2015-5262.html
- https://www.exploit-db.com/exploits/42698
- https://strobes.co/vi/cve/CVE-2015-7904/
- https://www.cvedetails.com/cve/CVE-2015-7900/
- https://cxsecurity.com/issue/WLB-2015090187
- https://www.securityweek.com/infinite-automation-patches-flaws-scadahmi-product/
