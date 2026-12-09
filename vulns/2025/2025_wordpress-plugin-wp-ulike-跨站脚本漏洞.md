---
title: WordPress plugin WP ULike 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2025-01-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZrxXWticbb9vL1PbiweEc0T5BeAefsTaUXSEKoc1HFJuvzIQjN_objUFQ5lzg5ShopraneJcO0U5Xw5f1iGSSPuSHwg_TwQ
references:
- https://avd.aliyun.com/detail?id=AVD-2024-7879
- https://freshysites.com/security-bulletins/wordpress-security-bulletin-wp-ulike-plugin-vulnerability-cve-2026-2358/
- https://github.com/advisories/GHSA-58hg-224j-wf29
- https://www.sentinelone.com/vulnerability-database/cve-2026-2358/
- https://wpscan.com/vulnerability/df05cba2-a8d1-422b-aeb2-e24c6a28400d/
- https://nvd.nist.gov/vuln/detail/CVE-2025-22738
- https://patchstack.com/database/wordpress/plugin/wp-ulike/vulnerability/wordpress-wp-ulike-plugin-4-7-6-cross-site-scripting-xss-vulnerability
- https://research.cleantalk.org/cve-2024-12770/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-ulike/wp-ulike-501-authenticated-contributor-stored-cross-site-scripting-via-shortcode-attribute
- https://research.cleantalk.org/cve-2024-7879/
- https://wpscan.com/vulnerability/e21f6a4e-f385-411b-8d91-0f38f9e6cdd3/
- https://seclists.org/fulldisclosure/2018/May/33
---

# WordPress plugin WP ULike 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZrxXWticbb9vL1PbiweEc0T5BeAefsTaUXSEKoc1HFJuvzIQjN_objUFQ5lzg5ShopraneJcO0U5Xw5f1iGSSPuSHwg_TwQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2025-01-17
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin WP ULike 4.7.6版本及之前版本存在跨站脚本漏洞，该漏洞源于在网页生成期间输入中和不当。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2024-7879
- https://freshysites.com/security-bulletins/wordpress-security-bulletin-wp-ulike-plugin-vulnerability-cve-2026-2358/
- https://github.com/advisories/GHSA-58hg-224j-wf29
- https://www.sentinelone.com/vulnerability-database/cve-2026-2358/
- https://wpscan.com/vulnerability/df05cba2-a8d1-422b-aeb2-e24c6a28400d/
- https://nvd.nist.gov/vuln/detail/CVE-2025-22738
- https://patchstack.com/database/wordpress/plugin/wp-ulike/vulnerability/wordpress-wp-ulike-plugin-4-7-6-cross-site-scripting-xss-vulnerability
- https://research.cleantalk.org/cve-2024-12770/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-ulike/wp-ulike-501-authenticated-contributor-stored-cross-site-scripting-via-shortcode-attribute
- https://research.cleantalk.org/cve-2024-7879/
- https://wpscan.com/vulnerability/e21f6a4e-f385-411b-8d91-0f38f9e6cdd3/
- https://seclists.org/fulldisclosure/2018/May/33
