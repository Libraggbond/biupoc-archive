---
title: WordPress plugin Survey Maker 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: Survey Maker
published: '2025-01-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8bf4nzHglNuYGntsMfunttTxI7BzASF6gKpcuN9Dlzv1xVfIwwP5T1MZaIgBltLIHh4uQRyQhcXwd06ixr9CJHqgSew2vw8diQxA
references:
- https://avd.aliyun.com/detail?id=AVD-2024-27996
- https://www.knowsafe.com/ti/info/0/993173
- https://cve.imfht.com/detail/CVE-2025-22664
- https://zone.ci/aliyun/ali_nvd/28548.html
- https://avd.aliyun.com/detail?id=AVD-2024-8488
- https://wpscan.com/vulnerability/394b81fa-e408-4523-af4e-03886b30e4f4/
- https://patchstack.com/database/wordpress/plugin/survey-maker/vulnerability/wordpress-survey-maker-plugin-5-1-3-5-cross-site-scripting-xss-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-22664
- https://wpscan.com/plugin/survey-maker/
- https://patchstack.com/database/wordpress/plugin/survey-maker/vulnerability/wordpress-survey-maker-plugin-5-1-8-8-cross-site-scripting-xss-vulnerability
- https://www.sentinelone.com/vulnerability-database/cve-2026-26370/
- https://freshysites.com/security-bulletins/wordpress-security-bulletin-survey-maker-plugin-vulnerability-cve-2026-26370/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/survey-maker/survey-maker-best-wordpress-survey-plugin-313-unauthenticated-stored-cross-site-scripting
---

# WordPress plugin Survey Maker 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8bf4nzHglNuYGntsMfunttTxI7BzASF6gKpcuN9Dlzv1xVfIwwP5T1MZaIgBltLIHh4uQRyQhcXwd06ixr9CJHqgSew2vw8diQxA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Survey Maker
- **收录日期**：2025-01-28
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Survey Maker 5.1.3.3及之前版本存在跨站脚本漏洞，该漏洞源于输入清理和输出转义不足，容易受到跨站脚本攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2024-27996
- https://www.knowsafe.com/ti/info/0/993173
- https://cve.imfht.com/detail/CVE-2025-22664
- https://zone.ci/aliyun/ali_nvd/28548.html
- https://avd.aliyun.com/detail?id=AVD-2024-8488
- https://wpscan.com/vulnerability/394b81fa-e408-4523-af4e-03886b30e4f4/
- https://patchstack.com/database/wordpress/plugin/survey-maker/vulnerability/wordpress-survey-maker-plugin-5-1-3-5-cross-site-scripting-xss-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-22664
- https://wpscan.com/plugin/survey-maker/
- https://patchstack.com/database/wordpress/plugin/survey-maker/vulnerability/wordpress-survey-maker-plugin-5-1-8-8-cross-site-scripting-xss-vulnerability
- https://www.sentinelone.com/vulnerability-database/cve-2026-26370/
- https://freshysites.com/security-bulletins/wordpress-security-bulletin-survey-maker-plugin-vulnerability-cve-2026-26370/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/survey-maker/survey-maker-best-wordpress-survey-plugin-313-unauthenticated-stored-cross-site-scripting
