---
title: Tailoring Management System SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: ''
product: Tailoring Management System
published: '2024-08-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1wL3GsTjWahf8oLCkFqscRz5zOQciYR2Popb1YQw8d5pjUEtiuAnKMzeoEhuRAmuoX0KXzgCdl4zSSPm-7iN16OK0bM
references:
- https://www.knowsafe.com/ti/info/0/988598
- https://cve.imfht.com/detail/CVE-2025-0947
- https://www.cnvd.org.cn/patchInfo/show/422681
- https://www.nsfocus.net/vulndb/115069
- https://vuldb.com/zh/?id.272075
- https://www.sxxdckj.com/cms/a/Tailor-Management-System-SQL-zhu-ru-lou-dong-CNVD-2023-29361.html
- https://avd.aliyun.com/detail?id=AVD-2025-0949
- https://www.sentinelone.com/vulnerability-database/cve-2024-10609/
- https://vuldb.com/submit/389047
- https://cert.kenet.or.ke/cve-2025-0943-isourcecode-tailoring-management-system-sql-injection-vulnerability
- https://www.sentinelone.com/vulnerability-database/cve-2025-0944/
- https://www.cve.org/CVERecord?id=CVE-2024-8171
- https://www.cve.org/CVERecord?id=CVE-2025-0950
- https://nvd.nist.gov/vuln/detail/cve-2024-8220
- https://blogs.cappriciosec.com/cve/242/CVE-2024-7455%20-%20Critical%20SQL%20Injection%20Vulnerability%20in%20itsourcecode%20Tailoring%20Management%20System
- https://www.cve.org/CVERecord?id=CVE-2025-0872
- https://cvefeed.io/vuln/detail/CVE-2025-0949
- https://www.sentinelone.com/vulnerability-database/cve-2024-6970/
- https://dbugs.ptsecurity.com/vulnerability/PT-2024-5174
- https://cert.kenet.or.ke/cve-2024-8570-tailoring-management-system-sql-injection-vulnerability
---

# Tailoring Management System SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1wL3GsTjWahf8oLCkFqscRz5zOQciYR2Popb1YQw8d5pjUEtiuAnKMzeoEhuRAmuoX0KXzgCdl4zSSPm-7iN16OK0bM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：Tailoring Management System
- **收录日期**：2024-08-06
- **PoC 状态**：Not yet public

## 描述

Tailoring Management System是itsourcecode开源的一个量身定制的管理系统。 Tailoring Management System 1.0版本存在SQL注入漏洞，该漏洞源于文件partedit.php的参数id会导致SQL注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.knowsafe.com/ti/info/0/988598
- https://cve.imfht.com/detail/CVE-2025-0947
- https://www.cnvd.org.cn/patchInfo/show/422681
- https://www.nsfocus.net/vulndb/115069
- https://vuldb.com/zh/?id.272075
- https://www.sxxdckj.com/cms/a/Tailor-Management-System-SQL-zhu-ru-lou-dong-CNVD-2023-29361.html
- https://avd.aliyun.com/detail?id=AVD-2025-0949
- https://www.sentinelone.com/vulnerability-database/cve-2024-10609/
- https://vuldb.com/submit/389047
- https://cert.kenet.or.ke/cve-2025-0943-isourcecode-tailoring-management-system-sql-injection-vulnerability
- https://www.sentinelone.com/vulnerability-database/cve-2025-0944/
- https://www.cve.org/CVERecord?id=CVE-2024-8171
- https://www.cve.org/CVERecord?id=CVE-2025-0950
- https://nvd.nist.gov/vuln/detail/cve-2024-8220
- https://blogs.cappriciosec.com/cve/242/CVE-2024-7455%20-%20Critical%20SQL%20Injection%20Vulnerability%20in%20itsourcecode%20Tailoring%20Management%20System
- https://www.cve.org/CVERecord?id=CVE-2025-0872
- https://cvefeed.io/vuln/detail/CVE-2025-0949
- https://www.sentinelone.com/vulnerability-database/cve-2024-6970/
- https://dbugs.ptsecurity.com/vulnerability/PT-2024-5174
- https://cert.kenet.or.ke/cve-2024-8570-tailoring-management-system-sql-injection-vulnerability
