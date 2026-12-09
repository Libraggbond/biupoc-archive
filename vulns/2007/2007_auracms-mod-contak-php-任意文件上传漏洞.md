---
title: AuraCMS mod/contak.php 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: AuraCMS mod
published: '2007-09-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/90FGHPnEAf4HxK7jKEcIIcbyloSdpfe02s9WaVBPhuhql80DljZJlpphnigXeOqEOGfyxtn0GcQBsIYvXzmSqX9ZYBAIPgwhfmQ
references:
- https://nvd.nist.gov/vuln/detail/CVE-2007-4905
- https://www.exploit-db.com/exploits/4390
- https://cve.imfht.com/detail/CVE-2007-4905?lang=en
- https://xfe-integration.xforce.ibm.com/search/AS206747
- https://exchange.xforce.ibmcloud.com/vulnerabilities/36539
---

# AuraCMS mod/contak.php 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/90FGHPnEAf4HxK7jKEcIIcbyloSdpfe02s9WaVBPhuhql80DljZJlpphnigXeOqEOGfyxtn0GcQBsIYvXzmSqX9ZYBAIPgwhfmQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：AuraCMS mod
- **收录日期**：2007-09-18
- **PoC 状态**：Not yet public

## 描述

AuraCMS 2.1中的mod/contak.php存在不限制文件上传漏洞，远程攻击者可以借助image参数上传并执行任意PHP文件，该操作把文件放入files/下。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2007-4905
- https://www.exploit-db.com/exploits/4390
- https://cve.imfht.com/detail/CVE-2007-4905?lang=en
- https://xfe-integration.xforce.ibm.com/search/AS206747
- https://exchange.xforce.ibmcloud.com/vulnerabilities/36539
