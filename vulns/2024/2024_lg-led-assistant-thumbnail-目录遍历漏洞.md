---
title: LG LED Assistant thumbnail 目录遍历漏洞
cve: ''
severity: 中危
type: Dir-traversal
vendor: ''
product: LG LED Assistant
published: '2024-08-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/96jLV3ADPW_-yQPO1aSUB4Gz56y7VsOsxp_-BLHWfdG8tZEmsnDJgpQojVt3g3GBsqAj1LbCu5u4vf_oqyRnKg4DcofP8Q
references:
- https://www.zerodayinitiative.com/advisories/ZDI-23-1223/
- https://avd.aliyun.com/detail?id=AVD-2023-4616
- https://nvd.nist.gov/vuln/detail/CVE-2023-4616
- https://www.tenable.com/security/research/tra-2024-08
- https://cve.imfht.com/vendor/LG%20Electronics
- https://lgsecurity.lge.com/bulletins/idproducts
- https://avd.aliyun.com/detail?id=AVD-2023-4614
- https://www.nsfocus.net/vulndb/95296
- https://www.fortiguard.com/encyclopedia/ips/54513
- https://nvd.nist.gov/vuln/detail/CVE-2024-2863
---

# LG LED Assistant thumbnail 目录遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/96jLV3ADPW_-yQPO1aSUB4Gz56y7VsOsxp_-BLHWfdG8tZEmsnDJgpQojVt3g3GBsqAj1LbCu5u4vf_oqyRnKg4DcofP8Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Dir-traversal
- **影响产品**：LG LED Assistant
- **收录日期**：2024-08-01
- **PoC 状态**：Not yet public

## 描述

/api/thumbnail端点中存在目录遍历漏洞，该漏洞是由于应用对fileName参数的值验证不当导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.zerodayinitiative.com/advisories/ZDI-23-1223/
- https://avd.aliyun.com/detail?id=AVD-2023-4616
- https://nvd.nist.gov/vuln/detail/CVE-2023-4616
- https://www.tenable.com/security/research/tra-2024-08
- https://cve.imfht.com/vendor/LG%20Electronics
- https://lgsecurity.lge.com/bulletins/idproducts
- https://avd.aliyun.com/detail?id=AVD-2023-4614
- https://www.nsfocus.net/vulndb/95296
- https://www.fortiguard.com/encyclopedia/ips/54513
- https://nvd.nist.gov/vuln/detail/CVE-2024-2863
