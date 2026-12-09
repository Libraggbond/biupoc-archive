---
title: WordPress plugin Links/Problem Reporter 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: Links Problem Reporter
published: '2025-01-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3DGoHexdXm_VIUBjJtaQi29NBaPM8LE-Y2RKMmPKmLUtEHrUdQx0HzSKbQnfj9d6cpZvT-NyVzbBd054I3gGywknkucEsb2HZEzUDN_CkrvqdQCH1g
references:
- https://www.knowsafe.com/ti/info/0/993110
- https://nvd.nist.gov/vuln/detail/CVE-2025-23834
- https://patchstack.com/database/wordpress/plugin/report-broken-links/vulnerability/wordpress-links-problem-reporter-plugin-2-6-0-reflected-cross-site-scripting-xss-vulnerability
- https://www.sentinelone.com/vulnerability-database/cve-2025-23834/
- https://wpscan.com/vulnerability/b3ee7ce6-9211-456a-a01c-f1ce082bf3a0/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/report-broken-links/linksproblem-reporter-260-reflected-cross-site-scripting
- https://github.com/advisories/GHSA-hfrm-5mmm-xv59
- https://nvd.nist.gov/vuln/detail/CVE-2025-23833
- https://patchstack.com/database/wordpress/plugin/report-broken-links/vulnerability/wordpress-links-problem-reporter-plugin-2-6-0-cross-site-scripting-xss-vulnerability
- https://wpscan.com/vulnerability/31009486-2fcb-435d-a987-f17d55d0e3cf/
---

# WordPress plugin Links/Problem Reporter 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3DGoHexdXm_VIUBjJtaQi29NBaPM8LE-Y2RKMmPKmLUtEHrUdQx0HzSKbQnfj9d6cpZvT-NyVzbBd054I3gGywknkucEsb2HZEzUDN_CkrvqdQCH1g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Links Problem Reporter
- **收录日期**：2025-01-18
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Links/Problem Reporter 2.6.0版本及之前版本存在跨站脚本漏洞，该漏洞源于网页生成过程中输入的中和不当，导致跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.knowsafe.com/ti/info/0/993110
- https://nvd.nist.gov/vuln/detail/CVE-2025-23834
- https://patchstack.com/database/wordpress/plugin/report-broken-links/vulnerability/wordpress-links-problem-reporter-plugin-2-6-0-reflected-cross-site-scripting-xss-vulnerability
- https://www.sentinelone.com/vulnerability-database/cve-2025-23834/
- https://wpscan.com/vulnerability/b3ee7ce6-9211-456a-a01c-f1ce082bf3a0/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/report-broken-links/linksproblem-reporter-260-reflected-cross-site-scripting
- https://github.com/advisories/GHSA-hfrm-5mmm-xv59
- https://nvd.nist.gov/vuln/detail/CVE-2025-23833
- https://patchstack.com/database/wordpress/plugin/report-broken-links/vulnerability/wordpress-links-problem-reporter-plugin-2-6-0-cross-site-scripting-xss-vulnerability
- https://wpscan.com/vulnerability/31009486-2fcb-435d-a987-f17d55d0e3cf/
