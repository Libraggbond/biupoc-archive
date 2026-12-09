---
title: WordPress plugin Flexmls IDX Plugin 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: Gin
published: '2025-01-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/K_V6cefCS16LQV1Azuts-hhWgYf3K4aDHHiJouMS1fHDOaOtDp6riu14oMNQkFJLClE0U7R2IKjVfstGTog3hOaFq2qTPXCfobzbjQ
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-0863
- https://patchstack.com/database/wordpress/plugin/flexmls-idx/vulnerability/wordpress-flexmls-idx-plugin-3-14-27-authenticated-contributor-stored-cross-site-scripting-vulnerability
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/flexmls-idx/flexmls-idx-plugin-31426-authenticated-contributor-stored-cross-site-scripting-via-api-parameters
- https://wpscan.com/vulnerability/f7e46ba6-166b-4a4b-8318-dd2ba6cecd43/
- https://nvd.nist.gov/vuln/detail/CVE-2026-25369
- https://patchstack.com/database/wordpress/plugin/flexmls-idx/vulnerability/wordpress-flexmls-idx-plugin-3-15-9-reflected-cross-site-scripting-xss-vulnerability
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/flexmls-idx/flexmls-idx-plugin-3159-reflected-cross-site-scripting
- https://cve.imfht.com/detail/CVE-2025-0863
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/flexmls-idx/flexmls-idx-31427-authenticated-contributor-stored-cross-site-scripting
- https://github.com/advisories/ghsa-g23c-v634-9ffv
---

# WordPress plugin Flexmls IDX Plugin 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/K_V6cefCS16LQV1Azuts-hhWgYf3K4aDHHiJouMS1fHDOaOtDp6riu14oMNQkFJLClE0U7R2IKjVfstGTog3hOaFq2qTPXCfobzbjQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Gin
- **收录日期**：2025-01-27
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Flexmls IDX Plugin 3.14.26版本及之前版本存在跨站脚本漏洞，该漏洞源于api_key和api_secret参数包含一个存储型跨站脚本漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-0863
- https://patchstack.com/database/wordpress/plugin/flexmls-idx/vulnerability/wordpress-flexmls-idx-plugin-3-14-27-authenticated-contributor-stored-cross-site-scripting-vulnerability
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/flexmls-idx/flexmls-idx-plugin-31426-authenticated-contributor-stored-cross-site-scripting-via-api-parameters
- https://wpscan.com/vulnerability/f7e46ba6-166b-4a4b-8318-dd2ba6cecd43/
- https://nvd.nist.gov/vuln/detail/CVE-2026-25369
- https://patchstack.com/database/wordpress/plugin/flexmls-idx/vulnerability/wordpress-flexmls-idx-plugin-3-15-9-reflected-cross-site-scripting-xss-vulnerability
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/flexmls-idx/flexmls-idx-plugin-3159-reflected-cross-site-scripting
- https://cve.imfht.com/detail/CVE-2025-0863
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/flexmls-idx/flexmls-idx-31427-authenticated-contributor-stored-cross-site-scripting
- https://github.com/advisories/ghsa-g23c-v634-9ffv
