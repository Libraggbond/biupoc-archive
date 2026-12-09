---
title: eZoneScripts Living Local php script 'editimage.php'远程任意文件上传漏洞
cve: ''
severity: 中危
type: 其他
vendor: ''
product: eZoneScripts
published: '2009-03-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gts8kKUk8Up6GoW-LDxM42TD4JI4iKnGU5Dpfy8XIhcntdqPDEsldLOi31IcbQj-s2hwhZYvu4B_5TgK4JVrjqrcReYNBLfnn0XBxY6GRHECGywLjlbou1hk70kARdzTf0O2Ib0nP7E
references:
- https://nvd.nist.gov/vuln/detail/CVE-2008-6530
- https://cve.mitre.org/cgi-bin/cvename.cgi?name=2008-6530
- https://exchange.xforce.ibmcloud.com/vulnerabilities/47215
- https://www.exploit-db.com/exploits/7408
- https://cxsecurity.com/cveproduct/13784/living_local/
- https://intel.enki-guard.com/?mode=vulnerabilities&q=CVE-2008-6530
---

# eZoneScripts Living Local php script 'editimage.php'远程任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gts8kKUk8Up6GoW-LDxM42TD4JI4iKnGU5Dpfy8XIhcntdqPDEsldLOi31IcbQj-s2hwhZYvu4B_5TgK4JVrjqrcReYNBLfnn0XBxY6GRHECGywLjlbou1hk70kARdzTf0O2Ib0nP7E) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：eZoneScripts
- **收录日期**：2009-03-27
- **PoC 状态**：Not yet public

## 描述

This Living Local php script是一个成员信息管理工具，可以实现对成员信息自动分类的存储到数据库中，并做为一个独立的网站使用。 eZoneScripts Living Local 1.1版本的editimage.php中存在无限制文件上传漏洞。远程认证管理员通过上传一个具有可执行扩展名的文件执行任意PHP代码并提交一个直接的请求来访问此上传文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2008-6530
- https://cve.mitre.org/cgi-bin/cvename.cgi?name=2008-6530
- https://exchange.xforce.ibmcloud.com/vulnerabilities/47215
- https://www.exploit-db.com/exploits/7408
- https://cxsecurity.com/cveproduct/13784/living_local/
- https://intel.enki-guard.com/?mode=vulnerabilities&q=CVE-2008-6530
