---
title: WordPress 插件 WPvivid 未授权访问漏洞
cve: ''
severity: 中危
type: Other
vendor: wordpress
product: WPvivid
published: '2024-06-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-h-P_E2CdRA-26757M6tT5AfN2dL51j6O4E_61poOYKj9x7-IwCCPW8tI75M0QISJu6kfR-URP-flQNs8J7LVHXkI_zrZKtpdg
references:
- https://www.venustech.com.cn/new_type/aqtg/20240301/27094.html
- https://avd.aliyun.com/detail?id=AVD-2023-4637
- https://nosec.org/m/share/4403.html
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wpvivid-backuprestore/wpvivid-backup-plugin-0990-missing-authorization-via-start-staging-and-get-staging-progress
- https://nvd.nist.gov/vuln/detail/CVE-2026-1357
- https://www.wordfence.com/blog/2026/02/800000-wordpress-sites-affected-by-arbitrary-file-upload-vulnerability-in-wpvivid-backup-wordpress-plugin/
- https://cyber.gov.rw/updates/article/security-alert-critical-wordpress-plugin-vulnerability-in-wpvivid-backup-cve-2026-1357/
- https://cn.wordpress.org/plugins/wpvivid-backuprestore/
---

# WordPress 插件 WPvivid 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-h-P_E2CdRA-26757M6tT5AfN2dL51j6O4E_61poOYKj9x7-IwCCPW8tI75M0QISJu6kfR-URP-flQNs8J7LVHXkI_zrZKtpdg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Other
- **影响产品**：WPvivid
- **收录日期**：2024-06-06
- **PoC 状态**：Not yet public

## 描述

WordPress 插件 WPvivid 存在未授权访问漏洞，此漏洞是当用户调用特定函数，例如wp_ajax_nopriv_wpvividstg_start_staging_free时，未充分验证用户的身份而导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.venustech.com.cn/new_type/aqtg/20240301/27094.html
- https://avd.aliyun.com/detail?id=AVD-2023-4637
- https://nosec.org/m/share/4403.html
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wpvivid-backuprestore/wpvivid-backup-plugin-0990-missing-authorization-via-start-staging-and-get-staging-progress
- https://nvd.nist.gov/vuln/detail/CVE-2026-1357
- https://www.wordfence.com/blog/2026/02/800000-wordpress-sites-affected-by-arbitrary-file-upload-vulnerability-in-wpvivid-backup-wordpress-plugin/
- https://cyber.gov.rw/updates/article/security-alert-critical-wordpress-plugin-vulnerability-in-wpvivid-backup-cve-2026-1357/
- https://cn.wordpress.org/plugins/wpvivid-backuprestore/
