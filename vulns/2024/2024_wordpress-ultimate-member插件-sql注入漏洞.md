---
title: WordPress Ultimate Member插件 SQL注入漏洞
cve: ''
severity: 高危
type: Injection
vendor: wordpress
product: WordPress
published: '2024-05-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YhhQdurv6PPfzljFQ0oOrq5aq12SQyDS9Flf75lwsz1xkEcpArdMw1gANdSly7Jo7zj-AJ5nY-ejU6FoBOGD88lq8UkyKlGfaOg
references:
- https://www.tenablecloud.cn/plugins/was/114227
- https://patchstack.com/database/wordpress/plugin/ultimate-member/vulnerability/wordpress-ultimate-member-plugin-2-9-1-unauthenticated-sql-injection-vulnerability
- https://avd.aliyun.com/detail?id=AVD-2024-1071
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/ultimate-member/ultimate-member-291-unauthenticated-sql-injection
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/ultimate-member/ultimate-member-292-authenticated-sql-injection
- https://www.securityweek.com/critical-flaw-in-popular-ultimate-member-wordpress-plugin/
- https://www.anquanke.com/post/id/293457
- https://cve.imfht.com/poc_detail/b284078ceb16ef74924cf3129619c172a892b72b
- https://www.sentinelone.com/vulnerability-database/cve-2025-0308/
- https://www.sentinelone.com/vulnerability-database/cve-2025-1702/
- https://wpscan.com/vulnerability/dcca7ed0-b088-4b7d-9e22-07b858367975/
- https://www.wordfence.com/blog/2024/02/2063-bounty-awarded-for-unauthenticated-sql-injection-vulnerability-patched-in-ultimate-member-wordpress-plugin/
- https://nvd.nist.gov/vuln/detail/CVE-2024-1071
- https://nvd.nist.gov/vuln/detail/CVE-2024-12276
- https://pentest-tools.com/vulnerabilities-exploits/wordpress-ultimate-member-213-282-sql-injection_22530
- https://github.com/gh-ost00/CVE-2024-1071-SQL-Injection
---

# WordPress Ultimate Member插件 SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YhhQdurv6PPfzljFQ0oOrq5aq12SQyDS9Flf75lwsz1xkEcpArdMw1gANdSly7Jo7zj-AJ5nY-ejU6FoBOGD88lq8UkyKlGfaOg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Injection
- **影响产品**：WordPress
- **收录日期**：2024-05-09
- **PoC 状态**：Not yet public

## 描述

WordPress Ultimate Member插件存在sql注入漏洞，该漏洞是由于应用对用户的请求中sorting的值验证不当导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.tenablecloud.cn/plugins/was/114227
- https://patchstack.com/database/wordpress/plugin/ultimate-member/vulnerability/wordpress-ultimate-member-plugin-2-9-1-unauthenticated-sql-injection-vulnerability
- https://avd.aliyun.com/detail?id=AVD-2024-1071
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/ultimate-member/ultimate-member-291-unauthenticated-sql-injection
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/ultimate-member/ultimate-member-292-authenticated-sql-injection
- https://www.securityweek.com/critical-flaw-in-popular-ultimate-member-wordpress-plugin/
- https://www.anquanke.com/post/id/293457
- https://cve.imfht.com/poc_detail/b284078ceb16ef74924cf3129619c172a892b72b
- https://www.sentinelone.com/vulnerability-database/cve-2025-0308/
- https://www.sentinelone.com/vulnerability-database/cve-2025-1702/
- https://wpscan.com/vulnerability/dcca7ed0-b088-4b7d-9e22-07b858367975/
- https://www.wordfence.com/blog/2024/02/2063-bounty-awarded-for-unauthenticated-sql-injection-vulnerability-patched-in-ultimate-member-wordpress-plugin/
- https://nvd.nist.gov/vuln/detail/CVE-2024-1071
- https://nvd.nist.gov/vuln/detail/CVE-2024-12276
- https://pentest-tools.com/vulnerabilities-exploits/wordpress-ultimate-member-213-282-sql-injection_22530
- https://github.com/gh-ost00/CVE-2024-1071-SQL-Injection
