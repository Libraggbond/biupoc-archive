---
title: HPE Operations Manager 远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: ''
product: HPE Operations Manager
published: '2016-08-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/foEsiTJDhAmOHkuNrv2jyrAurKuDEBelNyTxdPUp_rdwuF3I5yp5kMdE-Yb3DcPMPGaNJ987ZhtFDmkvz7cBjaWYcWV_PuYIJ3c
references:
- https://www.cvedetails.com/cve/CVE-2016-4373/
- https://support.hpe.com/hpesc/public/docDisplay?docId=c04762687&docLocale=en_US
- https://www1.szu.edu.cn/nc/view.asp?id=416
- https://vigilance.fr/vulnerability/HP-Operations-Manager-remote-code-execution-9214
- https://www.zerodayinitiative.com/advisories/zdi-09-085/
- https://support.hpe.com/hpesc/public/docDisplay?docId=c04953244&docLocale=en_US
- https://nvd.nist.gov/vuln/detail/CVE-2016-4373
---

# HPE Operations Manager 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/foEsiTJDhAmOHkuNrv2jyrAurKuDEBelNyTxdPUp_rdwuF3I5yp5kMdE-Yb3DcPMPGaNJ987ZhtFDmkvz7cBjaWYcWV_PuYIJ3c) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：HPE Operations Manager
- **收录日期**：2016-08-01
- **PoC 状态**：Not yet public

## 描述

HPE Operations Manager（OM）是美国惠普企业（Hewlett Packard Enterprise，HPE）公司的一套面向业务的企业级系统管理软件。该软件提供系统管理、应用管理、事件处理、业务展现等功能。AdminUI是其中的一个后台管理界面。 基于Linux、Unix和Solaris平台上的HPE OM 9.21.130之前的版本中的AdminUI框架中Apache Commons Collections (ACC)库存在远程代码执行漏洞。远程攻击者可借助序列化的Java对象利用该漏洞执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cvedetails.com/cve/CVE-2016-4373/
- https://support.hpe.com/hpesc/public/docDisplay?docId=c04762687&docLocale=en_US
- https://www1.szu.edu.cn/nc/view.asp?id=416
- https://vigilance.fr/vulnerability/HP-Operations-Manager-remote-code-execution-9214
- https://www.zerodayinitiative.com/advisories/zdi-09-085/
- https://support.hpe.com/hpesc/public/docDisplay?docId=c04953244&docLocale=en_US
- https://nvd.nist.gov/vuln/detail/CVE-2016-4373
