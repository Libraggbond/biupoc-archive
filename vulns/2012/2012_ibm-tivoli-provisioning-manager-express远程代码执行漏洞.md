---
title: IBM Tivoli Provisioning Manager Express远程代码执行漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: Express
published: '2012-03-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zPQsG14ZHPpBMLJRT2XPLhlX9zrS168SiV2Eq_q0nZoGcJeQT8wbuhLipXHxMgDcUCzpGNN0XePAvh4qRQDy-sv8qHgYR1R_btMLyVqavmYN6w72aaU9H8MV
references:
- https://www.zerodayinitiative.com/advisories/zdi-12-040/
- https://cve.imfht.com/detail/CVE-2012-0199
- https://www.nsfocus.net/vulndb/18899
- https://www.cnvd.org.cn/webinfo/show/2919
- https://exchange.xforce.ibmcloud.com/vulnerabilities/73034
- https://cve.imfht.com/detail/CVE-2012-0198
- https://www.cvedetails.com/version/481639/IBM-Tivoli-Provisioning-Manager-Express-For-Software-Distrib.html
- https://advisories.checkpoint.com/defense/advisories/public/2012/cpai-2012-214.html/
- https://cve.imfht.com/intel/513630?lang=en
---

# IBM Tivoli Provisioning Manager Express远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zPQsG14ZHPpBMLJRT2XPLhlX9zrS168SiV2Eq_q0nZoGcJeQT8wbuhLipXHxMgDcUCzpGNN0XePAvh4qRQDy-sv8qHgYR1R_btMLyVqavmYN6w72aaU9H8MV) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Express
- **收录日期**：2012-03-06
- **PoC 状态**：Not yet public

## 描述

IBM Tivoli Provisioning Manager允许通过服务器、存储器和网络自动化在整个数据中心实现随需应变的计算。 IBM Tivoli Provisioning Manager Express for Software Distribution 4.1.1版本中存在远程代码执行漏洞。攻击者可利用该漏洞在使用受影响控件（典型如IE）的应用程序上下文中写入任意数据到本地文件，进而执行该数据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.zerodayinitiative.com/advisories/zdi-12-040/
- https://cve.imfht.com/detail/CVE-2012-0199
- https://www.nsfocus.net/vulndb/18899
- https://www.cnvd.org.cn/webinfo/show/2919
- https://exchange.xforce.ibmcloud.com/vulnerabilities/73034
- https://cve.imfht.com/detail/CVE-2012-0198
- https://www.cvedetails.com/version/481639/IBM-Tivoli-Provisioning-Manager-Express-For-Software-Distrib.html
- https://advisories.checkpoint.com/defense/advisories/public/2012/cpai-2012-214.html/
- https://cve.imfht.com/intel/513630?lang=en
