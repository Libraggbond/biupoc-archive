---
title: Avaya IP Office Customer Call Reporter ‘ImageUpload.ashx’远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: microsoft
product: Avaya IP Office
published: '2012-07-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/X2ejZE_WorqOO2GFiqzj6wXUuQ1QKDdXyhoQcqFnlgbwt3ToZBFAG0BGnBD5b2TJ8GDTHmUxr6l4zGAOO1W4iCpTdFnHnMdY4YMGYLW4fymZEEDf3LUfDoqo2KsNhRcQZ3_Ri9vNyOxAEAeHKAc
references:
- https://avd.aliyun.com/detail?id=AVD-2012-3811
- https://www.nsfocus.net/vulndb/20183
- https://www.rapid7.com/db/modules/exploit/windows/http/avaya_ccr_imageupload_exec/
- https://www.linuxidc.com/Linux/2012-08/66960.htm
- https://app.opencve.io/cve/?product=ip_office&vendor=avaya
- https://nvd.nist.gov/vuln/detail/CVE-2012-3811
- https://www.zerodayinitiative.com/advisories/ZDI-12-106/
- https://www.exploit-db.com/exploits/21847
- https://access.redhat.com/security/cve/cve-2012-3811
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.APP:AVAYA-CCRWEBCLIENT-RCE.html
---

# Avaya IP Office Customer Call Reporter ‘ImageUpload.ashx’远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/X2ejZE_WorqOO2GFiqzj6wXUuQ1QKDdXyhoQcqFnlgbwt3ToZBFAG0BGnBD5b2TJ8GDTHmUxr6l4zGAOO1W4iCpTdFnHnMdY4YMGYLW4fymZEEDf3LUfDoqo2KsNhRcQZ3_Ri9vNyOxAEAeHKAc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Avaya IP Office
- **收录日期**：2012-07-04
- **PoC 状态**：Not yet public

## 描述

Avaya IP Office是美国Avaya公司的一套可堆叠、可扩展的单一小型企业通信系统。该系统可通过基于PC的单一门户管理语音通信、即时消息和电子邮件，并支持多种拖放式应用工具。 Avaya IP Office Customer Call Reporter中的Wallboard应用程序内的ImageUpload.ashx中存在远程代码执行漏洞。攻击者可利用该漏洞以用户运行受影响应用程序的权限执行任意代码。Avaya IP Office Customer Call Reporter 7.0版本和8.0版本中存在漏洞，其他版本也可能受到影响。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2012-3811
- https://www.nsfocus.net/vulndb/20183
- https://www.rapid7.com/db/modules/exploit/windows/http/avaya_ccr_imageupload_exec/
- https://www.linuxidc.com/Linux/2012-08/66960.htm
- https://app.opencve.io/cve/?product=ip_office&vendor=avaya
- https://nvd.nist.gov/vuln/detail/CVE-2012-3811
- https://www.zerodayinitiative.com/advisories/ZDI-12-106/
- https://www.exploit-db.com/exploits/21847
- https://access.redhat.com/security/cve/cve-2012-3811
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.APP:AVAYA-CCRWEBCLIENT-RCE.html
