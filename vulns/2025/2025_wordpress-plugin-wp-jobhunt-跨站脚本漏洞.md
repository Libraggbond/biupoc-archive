---
title: WordPress plugin WP JobHunt 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress plugin WP JobHunt
published: '2025-10-14 01:03:26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xhymNEoEpZUMQWY8EluGsVh05jnMxGtX5yje79d9MCt1JsaRQUajlrcSApKn6uSX574BRcwTEpdUPMCMDrS2W8uSQXwYupC7aA
references:
- https://patchstack.com/database/wordpress/plugin/wp-jobhunt/vulnerability/wordpress-wp-jobhunt-plugin-7-7-missing-authorization-to-authenticated-candidate-stored-cross-site-scripting-via-status-vulnerability
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-jobhunt/wp-jobhunt-76-authenticated-candidate-stored-cross-site-scripting-via-cs-job-title
- https://nvd.nist.gov/vuln/detail/CVE-2025-7781
- https://wpscan.com/plugin/wp-jobhunt/
- https://github.com/advisories/GHSA-7pwr-chwv-jj76
- https://patchstack.com/database/wordpress/plugin/wp-jobhunt/vulnerability/wordpress-wp-jobhunt-plugin-7-6-authenticated-candidate-stored-cross-site-scripting-via-cs-job-title-vulnerability
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-jobhunt/wp-jobhunt-77-missing-authorization-to-authenticated-candidate-stored-cross-site-scripting-via-status
- https://medium.com/@islem.meghnine/from-broken-access-control-to-mass-account-takeover-88d599489f45
- https://github.com/YOLOP0wn/wp-jobhunt-exploit
---

# WordPress plugin WP JobHunt 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xhymNEoEpZUMQWY8EluGsVh05jnMxGtX5yje79d9MCt1JsaRQUajlrcSApKn6uSX574BRcwTEpdUPMCMDrS2W8uSQXwYupC7aA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress plugin WP JobHunt
- **收录日期**：2025-10-14 01:03:26
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台具有在基于PHP和MySQL的服务器上架设个人博客网站的功能。WordPress plugin是一个应用插件。 WordPress plugin WP JobHunt 7.6及之前版本存在跨站脚本漏洞，该漏洞源于对参数cs_job_title输入清理和转义不足，可能导致存储型跨站脚本攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://patchstack.com/database/wordpress/plugin/wp-jobhunt/vulnerability/wordpress-wp-jobhunt-plugin-7-7-missing-authorization-to-authenticated-candidate-stored-cross-site-scripting-via-status-vulnerability
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-jobhunt/wp-jobhunt-76-authenticated-candidate-stored-cross-site-scripting-via-cs-job-title
- https://nvd.nist.gov/vuln/detail/CVE-2025-7781
- https://wpscan.com/plugin/wp-jobhunt/
- https://github.com/advisories/GHSA-7pwr-chwv-jj76
- https://patchstack.com/database/wordpress/plugin/wp-jobhunt/vulnerability/wordpress-wp-jobhunt-plugin-7-6-authenticated-candidate-stored-cross-site-scripting-via-cs-job-title-vulnerability
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-jobhunt/wp-jobhunt-77-missing-authorization-to-authenticated-candidate-stored-cross-site-scripting-via-status
- https://medium.com/@islem.meghnine/from-broken-access-control-to-mass-account-takeover-88d599489f45
- https://github.com/YOLOP0wn/wp-jobhunt-exploit
