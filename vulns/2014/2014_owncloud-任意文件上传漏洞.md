---
title: OwnCloud 任意文件上传漏洞
cve: ''
severity: 中危
type: 其他
vendor: owncloud
product: OwnCloud
published: '2014-03-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nOOpGbY-p99OEg4_5JwG6bPCnvBEUtmV3dcdAoxgeQjBE9gPE687hRCWMFucKMhDFB5oCAgLmkNXDqMr
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2012-4491
- https://avd.aliyun.com/detail?id=AVD-2015-3013
- https://www.exploit-db.com/exploits/32162
- https://exchange.xforce.ibmcloud.com/vulnerabilities/91757
- https://nvd.nist.gov/vuln/detail/CVE-2014-2044
- https://owncloud.com/security-advisories/cve-2021-33828/
- https://qkl.seebug.org/vuldb/ssvid-61938
- https://qkl.seebug.org/vuldb/ssvid-61727
- https://avd.aliyun.com/detail?id=AVD-2023-49105
- https://www.tenablecloud.cn/plugins/nessus/189276
---

# OwnCloud 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nOOpGbY-p99OEg4_5JwG6bPCnvBEUtmV3dcdAoxgeQjBE9gPE687hRCWMFucKMhDFB5oCAgLmkNXDqMr) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：OwnCloud
- **收录日期**：2014-03-15
- **PoC 状态**：Not yet public

## 描述

OwnCloud是德国OwnCloud公司的一套免费且开源的个人云存储解决方案；OwnCloud Server是一个服务器版。PHPExcel是一个基于微软的OpenXML标准和PHP语言的用于操作Office Excel文档的PHP类库，它能够读取、写入不同格式的电子表格。该方案提供文件管理、音乐存储、日历等功能。 OwnCloud 5.0.5及之前版本中存在不完整黑名单漏洞。远程攻击者可通过上传特制的文件，并访问上传的PHP文件利用该漏洞执行任意PHP代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2012-4491
- https://avd.aliyun.com/detail?id=AVD-2015-3013
- https://www.exploit-db.com/exploits/32162
- https://exchange.xforce.ibmcloud.com/vulnerabilities/91757
- https://nvd.nist.gov/vuln/detail/CVE-2014-2044
- https://owncloud.com/security-advisories/cve-2021-33828/
- https://qkl.seebug.org/vuldb/ssvid-61938
- https://qkl.seebug.org/vuldb/ssvid-61727
- https://avd.aliyun.com/detail?id=AVD-2023-49105
- https://www.tenablecloud.cn/plugins/nessus/189276
