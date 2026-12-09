---
title: Dale Mooney Moon Gallery Upload.PHP 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Dale Mooney Moon Gallery
published: '2007-08-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xUzeAVtMk8eINkgw2vbznYulaC89MFNy5mtVrV2jUTnHuQ0llIf0qGiW7IHlzH9sT_0FiX6qayQ-xe7PPk-BpclOOmEDFJzqKhhWAqQ0Bf9RChA
references:
- https://nvd.nist.gov/vuln/detail/CVE-2007-4610
- https://cxsecurity.com/cveproduct/11338/moon_gallery/
- https://cve.imfht.com/detail/CVE-2007-4610?lang=en
- https://cxsecurity.com/issue/WLB-2007080144
- http://opencve.cisoteria.com/cve?vendor=dale_mooney
- https://www.threatquarters.com/cves/CVE-2007-4610
---

# Dale Mooney Moon Gallery Upload.PHP 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xUzeAVtMk8eINkgw2vbznYulaC89MFNy5mtVrV2jUTnHuQ0llIf0qGiW7IHlzH9sT_0FiX6qayQ-xe7PPk-BpclOOmEDFJzqKhhWAqQ0Bf9RChA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Dale Mooney Moon Gallery
- **收录日期**：2007-08-31
- **PoC 状态**：Not yet public

## 描述

Moonware (又称Dale Mooney Gallery)的config/upload.php中存在不限制文件上传漏洞。远程攻击者可以上传并执行任意images/的PHP文件，且与config/admin.php相关。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2007-4610
- https://cxsecurity.com/cveproduct/11338/moon_gallery/
- https://cve.imfht.com/detail/CVE-2007-4610?lang=en
- https://cxsecurity.com/issue/WLB-2007080144
- http://opencve.cisoteria.com/cve?vendor=dale_mooney
- https://www.threatquarters.com/cves/CVE-2007-4610
