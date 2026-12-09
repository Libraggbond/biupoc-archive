---
title: Honeywell ScanServer ActiveX控件释放后重用远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: Honeywell ScanServer
published: '2011-03-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/83vOsYvn8SCAXFy2csiehVeTpYYtyL21_XqnMrqwCVnNkR9n7QXO4UqJfm2vpaFTlae-LnnTrzk9iK8g_MhL1n0zFptXBSDi_6rBOcgWl3c9ATdpxB947gYw9uVRLkSQOowfSw
references:
- https://www.cve.org/CVERecord?id=CVE-2011-0331
- https://cve.imfht.com/detail/CVE-2011-0331?lang=en
- https://www.threatquarters.com/cves/CVE-2011-0331
- https://vulmon.com/searchpage?q=honeywell&sortby=byriskscore&scoretype=vmscore&page=4
- https://app.opencve.io/cve/?vendor=honeywell
---

# Honeywell ScanServer ActiveX控件释放后重用远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/83vOsYvn8SCAXFy2csiehVeTpYYtyL21_XqnMrqwCVnNkR9n7QXO4UqJfm2vpaFTlae-LnnTrzk9iK8g_MhL1n0zFptXBSDi_6rBOcgWl3c9ATdpxB947gYw9uVRLkSQOowfSw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Honeywell ScanServer
- **收录日期**：2011-03-23
- **PoC 状态**：Not yet public

## 描述

Honeywell International ScanServer是美国霍尼韦尔国际（Honeywell International）公司的一款扫描服务器。 Honeywell ScanServer ActiveX控件780.0.20.5版本的addOSPLext()方法中存在释放后使用漏洞。远程攻击者可利用特制web页面，解引用已释放的内存，并可借助特制HTML文档执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cve.org/CVERecord?id=CVE-2011-0331
- https://cve.imfht.com/detail/CVE-2011-0331?lang=en
- https://www.threatquarters.com/cves/CVE-2011-0331
- https://vulmon.com/searchpage?q=honeywell&sortby=byriskscore&scoretype=vmscore&page=4
- https://app.opencve.io/cve/?vendor=honeywell
