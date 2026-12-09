---
title: WordPress plugin Slider & Popup Builder by Depicter SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: wordpress
product: Slider Popup Builder by Depicter
published: '2025-05-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/a7DXPvBp6wI0UIvS0Mk4ufzJbAUympEWKBYARcfyzL2l7B92TxCPn1wYZ3sqDuiZtkb9G3mFWSL2ImZ84j6kGOZ4f60sWgF1qCSmvNmmf0gCX-nCPRXJVA
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-2011
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/depicter/slider-popup-builder-by-depicter-361-unauthenticated-sql-injection-via-s-parameter
- https://www.exploit-db.com/exploits/52285
- https://github.com/datagoboom/CVE-2025-2011
- https://www.sentinelone.com/vulnerability-database/cve-2025-2011/
- https://patchstack.com/database/wordpress/plugin/depicter/vulnerability/wordpress-depicter-slider-plugin-3-6-1-unauthenticated-sql-injection-via-s-parameter-vulnerability
- https://cloud.tencent.com/developer/article/2611617
- https://dbugs.ptsecurity.com/vulnerability/PT-2025-19874
- https://www.ameeba.com/blog/cve-2025-2011-sql-injection-vulnerability-in-depicter-s-slider-popup-builder-for-wordpress/
---

# WordPress plugin Slider & Popup Builder by Depicter SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/a7DXPvBp6wI0UIvS0Mk4ufzJbAUympEWKBYARcfyzL2l7B92TxCPn1wYZ3sqDuiZtkb9G3mFWSL2ImZ84j6kGOZ4f60sWgF1qCSmvNmmf0gCX-nCPRXJVA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Slider Popup Builder by Depicter
- **收录日期**：2025-05-09
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Slider & Popup Builder by Depicter 3.6.1及之前版本存在安全漏洞，该漏洞源于s参数清理和转义不足，可能导致SQL注入攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-2011
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/depicter/slider-popup-builder-by-depicter-361-unauthenticated-sql-injection-via-s-parameter
- https://www.exploit-db.com/exploits/52285
- https://github.com/datagoboom/CVE-2025-2011
- https://www.sentinelone.com/vulnerability-database/cve-2025-2011/
- https://patchstack.com/database/wordpress/plugin/depicter/vulnerability/wordpress-depicter-slider-plugin-3-6-1-unauthenticated-sql-injection-via-s-parameter-vulnerability
- https://cloud.tencent.com/developer/article/2611617
- https://dbugs.ptsecurity.com/vulnerability/PT-2025-19874
- https://www.ameeba.com/blog/cve-2025-2011-sql-injection-vulnerability-in-depicter-s-slider-popup-builder-for-wordpress/
