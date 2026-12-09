---
title: WordPress plugin Database Backup and check Tables Automated With Scheduler 路径遍历漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: wordpress
product: WordPress
published: '2024-12-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ISy0kLfTJLF61bUeyNmzShdEiED2-IHf_VXAKfn5yqoRdLRL_KetbOAfixgVOVOFN4R5yeg9Hg3GvXeT-2r4NpGmMEJJD2bH8UVqiD7PNNtH_il6Kc9dtp12mXTVgOD8Hnfo7ARYtXLzerGiXAW6JswWVaW4
references:
- https://nvd.nist.gov/vuln/detail/CVE-2024-12850
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/database-backup/database-backup-and-check-tables-automated-with-scheduler-2024-232-authenticated-admin-arbitrary-file-read
- https://github.com/advisories/GHSA-2892-38r6-x4ff
- https://www.cve.org/CVERecord?id=CVE-2024-13910
- https://cve.imfht.com/detail/CVE-2024-12850
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/database-backup
- https://access.redhat.com/security/cve/cve-2024-12850
- https://www.cvedetails.com/cve/CVE-2024-12850/
- https://cve.imfht.com/product/Database%20Backup%20and%20Table%20Integrity%20Check%20with%20Automated%20Scheduling
---

# WordPress plugin Database Backup and check Tables Automated With Scheduler 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ISy0kLfTJLF61bUeyNmzShdEiED2-IHf_VXAKfn5yqoRdLRL_KetbOAfixgVOVOFN4R5yeg9Hg3GvXeT-2r4NpGmMEJJD2bH8UVqiD7PNNtH_il6Kc9dtp12mXTVgOD8Hnfo7ARYtXLzerGiXAW6JswWVaW4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：WordPress
- **收录日期**：2024-12-26
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Database Backup and check Tables Automated With Scheduler 2024 2.32及之前版本存在路径遍历漏洞，该漏洞源于容易通过database_backup_ajax_download()函数受到目录遍历的攻击，从而允许认证攻击者读取服务器上的任意文件内容。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2024-12850
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/database-backup/database-backup-and-check-tables-automated-with-scheduler-2024-232-authenticated-admin-arbitrary-file-read
- https://github.com/advisories/GHSA-2892-38r6-x4ff
- https://www.cve.org/CVERecord?id=CVE-2024-13910
- https://cve.imfht.com/detail/CVE-2024-12850
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/database-backup
- https://access.redhat.com/security/cve/cve-2024-12850
- https://www.cvedetails.com/cve/CVE-2024-12850/
- https://cve.imfht.com/product/Database%20Backup%20and%20Table%20Integrity%20Check%20with%20Automated%20Scheduling
