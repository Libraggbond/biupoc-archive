---
title: Zimbra Collaboration 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: zimbra
product: Zimbra
published: '2024-05-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0L2Ye7sUDwYp-rvvzoyboY1vdAwW0_KzLrdvAOjw71xxXOb6vT2dMN7NbGsExM7nt5zTIFAXIf7OOIiYvxbalwS5
references:
- https://wiki.zimbra.com/wiki/Zimbra_Security_Advisories
- https://wiki.zimbra.com/index.php?title=Zimbra_Security_Advisories
- https://www.cvedetails.com/vulnerability-list/vendor_id-7863/product_id-90865/version_id-662246/Zimbra-Collaboration-9.0.0.html?page=1&order=1
- https://www.cvedetails.com/vulnerability-list/vendor_id-7863/Zimbra.html?page=1&order=8
- https://cve.circl.lu/search?vendor=synacor&product=zimbra_collaboration_suite
- https://www.sentinelone.com/vulnerability-database/cve-2025-27915/
- https://www.rapid7.com/db/vulnerabilities/zimbra-collaboration-cve-2024-33536/
- https://www.cve.circl.lu/search?vendor=zimbra&product=collaboration
- https://www.cvedetails.com/vulnerability-list/vendor_id-7863/opxss-1/Zimbra.html
- https://censys.com/advisory/cve-2024-27443/
- https://www.sentinelone.com/vulnerability-database/cve-2025-66376/
---

# Zimbra Collaboration 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0L2Ye7sUDwYp-rvvzoyboY1vdAwW0_KzLrdvAOjw71xxXOb6vT2dMN7NbGsExM7nt5zTIFAXIf7OOIiYvxbalwS5) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Zimbra
- **收录日期**：2024-05-23
- **PoC 状态**：Not yet public

## 描述

Zimbra Collaboration存在跨站脚本漏洞。此漏洞是由于error.jsp对于接收的参数缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://wiki.zimbra.com/wiki/Zimbra_Security_Advisories
- https://wiki.zimbra.com/index.php?title=Zimbra_Security_Advisories
- https://www.cvedetails.com/vulnerability-list/vendor_id-7863/product_id-90865/version_id-662246/Zimbra-Collaboration-9.0.0.html?page=1&order=1
- https://www.cvedetails.com/vulnerability-list/vendor_id-7863/Zimbra.html?page=1&order=8
- https://cve.circl.lu/search?vendor=synacor&product=zimbra_collaboration_suite
- https://www.sentinelone.com/vulnerability-database/cve-2025-27915/
- https://www.rapid7.com/db/vulnerabilities/zimbra-collaboration-cve-2024-33536/
- https://www.cve.circl.lu/search?vendor=zimbra&product=collaboration
- https://www.cvedetails.com/vulnerability-list/vendor_id-7863/opxss-1/Zimbra.html
- https://censys.com/advisory/cve-2024-27443/
- https://www.sentinelone.com/vulnerability-database/cve-2025-66376/
