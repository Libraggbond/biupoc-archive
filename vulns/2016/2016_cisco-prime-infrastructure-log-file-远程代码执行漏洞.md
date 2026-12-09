---
title: Cisco Prime Infrastructure Log File 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: cisco
product: Cisco Prime Infrastructure
published: '2016-03-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/W6WPM-baqxxci5UjjD3nAvgbTDu6H9Etfz_x-kfIKE5eSOCc7Ri0f3EnpkjUx_-06FX4CwFQgXOATi9M-G7POPGSybZPle7bLfbQzqe1UYqABd6QfzTs
references:
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-20160302-cpi1.html
- https://cve.imfht.com/detail/CVE-2016-1359
- https://www.nsfocus.net/vulndb/32588
- https://www.anquanke.com/post/id/178700
- https://srcincite.io/blog/2019/05/17/panic-at-the-cisco-unauthenticated-rce-in-prime-infrastructure.html
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-20190515-pi-rce.html
- https://www.exploit-db.com/exploits/45555
- https://www.exploit-db.com/exploits/47016
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-20160302-cpi1
---

# Cisco Prime Infrastructure Log File 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/W6WPM-baqxxci5UjjD3nAvgbTDu6H9Etfz_x-kfIKE5eSOCc7Ri0f3EnpkjUx_-06FX4CwFQgXOATi9M-G7POPGSybZPle7bLfbQzqe1UYqABd6QfzTs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Cisco Prime Infrastructure
- **收录日期**：2016-03-04
- **PoC 状态**：Not yet public

## 描述

Cisco Prime Infrastructure（PI）是美国思科（Cisco）公司的一套通过Cisco Prime LAN Management Solution（LMS）和Cisco Prime Network Control System（NCS）技术进行无线管理的解决方案。 Cisco PI 3.0版本中存在安全漏洞，该漏洞源于程序引用系统日志文件时没有正确验证输入。远程攻击者可通过发送特制的HTTP请求利用该漏洞修改系统日志，执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-20160302-cpi1.html
- https://cve.imfht.com/detail/CVE-2016-1359
- https://www.nsfocus.net/vulndb/32588
- https://www.anquanke.com/post/id/178700
- https://srcincite.io/blog/2019/05/17/panic-at-the-cisco-unauthenticated-rce-in-prime-infrastructure.html
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-20190515-pi-rce.html
- https://www.exploit-db.com/exploits/45555
- https://www.exploit-db.com/exploits/47016
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-20160302-cpi1
