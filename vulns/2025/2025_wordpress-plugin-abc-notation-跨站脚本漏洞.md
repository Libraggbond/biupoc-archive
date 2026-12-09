---
title: WordPress plugin ABC Notation 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2025-01-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/G5FB9NLXLbky36R_e-rZtPklDgBdDUGEtHSs-WNvBFEycm0OO3IsZEsKN06ke1_CaHhZmuKBaF8eUPPAGuYsvBdUWG5JiHwr8ZJR
references:
- https://www.knowsafe.com/ti/info/0/993134
- https://patchstack.com/database/wordpress/plugin/abc-notation/vulnerability/wordpress-abc-notation-plugin-6-1-3-cross-site-scripting-xss-vulnerability
- https://github.com/advisories/GHSA-gx5m-654g-3xrj
- https://dbugs.ptsecurity.com/vulnerability/PT-2025-2217
- https://nvd.nist.gov/vuln/detail/CVE-2025-31895
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/abc-notation/abc-notation-613-authenticated-contributor-stored-cross-site-scripting-1
- https://wpscan.com/vulnerability/5646f7ce-9695-41f1-baed-24c95657ea86/
- https://cert.kenet.or.ke/cve-2024-13551-wordpress-abc-notation-plugin-stored-cross-site-scripting-vulnerability
---

# WordPress plugin ABC Notation 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/G5FB9NLXLbky36R_e-rZtPklDgBdDUGEtHSs-WNvBFEycm0OO3IsZEsKN06ke1_CaHhZmuKBaF8eUPPAGuYsvBdUWG5JiHwr8ZJR) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2025-01-27
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin ABC Notation 6.1.3版本及之前版本存在跨站脚本漏洞，该漏洞源于abcjs函数包含一个存储型跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.knowsafe.com/ti/info/0/993134
- https://patchstack.com/database/wordpress/plugin/abc-notation/vulnerability/wordpress-abc-notation-plugin-6-1-3-cross-site-scripting-xss-vulnerability
- https://github.com/advisories/GHSA-gx5m-654g-3xrj
- https://dbugs.ptsecurity.com/vulnerability/PT-2025-2217
- https://nvd.nist.gov/vuln/detail/CVE-2025-31895
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/abc-notation/abc-notation-613-authenticated-contributor-stored-cross-site-scripting-1
- https://wpscan.com/vulnerability/5646f7ce-9695-41f1-baed-24c95657ea86/
- https://cert.kenet.or.ke/cve-2024-13551-wordpress-abc-notation-plugin-stored-cross-site-scripting-vulnerability
