---
title: IceHrm 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: ''
product: IceHrm
published: '2024-01-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-hK3w_AgJLduRcWGd7nGXn0Oye65xpRtbmvk1WBCZNuhQb8rbuo4NEK_zqB9hOTKcnh-qg
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2022-23509
- https://nvd.nist.gov/vuln/detail/CVE-2023-6282
- https://www.incibe.es/en/incibe-cert/notices/aviso/cross-site-scripting-vulnerability-icehrm
- https://avd.aliyun.com/detail?id=AVD-2022-25015
- https://cve.imfht.com/detail/CVE-2021-38822
- https://www.nsfocus.net/vulndb/96589
- https://www.exploit-db.com/exploits/50032
- https://cvedb.shodan.io/dashboard/vulnerabilities?product=icehrm
- https://avd.aliyun.com/detail?id=AVD-2024-46073
---

# IceHrm 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-hK3w_AgJLduRcWGd7nGXn0Oye65xpRtbmvk1WBCZNuhQb8rbuo4NEK_zqB9hOTKcnh-qg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：IceHrm
- **收录日期**：2024-01-26
- **PoC 状态**：Not yet public

## 描述

IceHrm是一套人力资源管理（Hrm）系统。该系统包括员工管理、休假管理和薪酬管理等功能。 IceHrm 23.0.0.OS版本存在跨站脚本漏洞，该漏洞源于没有充分编码用户控制的输入，可以通过 /icehrm/app/fileupload_page.php 中的多个参数导致跨站脚本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2022-23509
- https://nvd.nist.gov/vuln/detail/CVE-2023-6282
- https://www.incibe.es/en/incibe-cert/notices/aviso/cross-site-scripting-vulnerability-icehrm
- https://avd.aliyun.com/detail?id=AVD-2022-25015
- https://cve.imfht.com/detail/CVE-2021-38822
- https://www.nsfocus.net/vulndb/96589
- https://www.exploit-db.com/exploits/50032
- https://cvedb.shodan.io/dashboard/vulnerabilities?product=icehrm
- https://avd.aliyun.com/detail?id=AVD-2024-46073
