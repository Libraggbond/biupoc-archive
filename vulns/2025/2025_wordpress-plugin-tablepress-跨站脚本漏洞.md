---
title: WordPress plugin TablePress 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress plugin TablePress
published: '2025-09-02 00:04:46'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/hcFwXsCAfnI25wqKerM5scp9h9J2teQ-s9UQXaTsB0HNYZypcf69NZO_NN4Yex4pV__SwrELI7lzGG_6jCcZB_syu50
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-9500
- https://www.searchenginejournal.com/tablepress-wordpress-plugin-vulnerability-affects-700000-sites/554909/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/tablepress/tablepress-312-authenticated-contributor-dom-based-stored-cross-site-scripting-via-multiple-parameters
- https://patchstack.com/database/wordpress/plugin/tablepress/vulnerability/wordpress-tablepress-plugin-3-2-authenticated-contributor-stored-cross-site-scripting-via-shortcode-debug-parameter-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-2685
- https://tablepress.org/release-announcement-tablepress-3-1-3/
- https://wpscan.com/vulnerability/fdba1d77-a469-4ad5-bab2-8acfac83cf2c/
- https://avd.aliyun.com/detail?id=AVD-2025-2685
---

# WordPress plugin TablePress 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hcFwXsCAfnI25wqKerM5scp9h9J2teQ-s9UQXaTsB0HNYZypcf69NZO_NN4Yex4pV__SwrELI7lzGG_6jCcZB_syu50) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress plugin TablePress
- **收录日期**：2025-09-02 00:04:46
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin TablePress 3.2及之前版本存在跨站脚本漏洞，该漏洞源于参数shortcode_debug存在存储型跨站脚本漏洞，可能导致注入任意Web脚本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-9500
- https://www.searchenginejournal.com/tablepress-wordpress-plugin-vulnerability-affects-700000-sites/554909/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/tablepress/tablepress-312-authenticated-contributor-dom-based-stored-cross-site-scripting-via-multiple-parameters
- https://patchstack.com/database/wordpress/plugin/tablepress/vulnerability/wordpress-tablepress-plugin-3-2-authenticated-contributor-stored-cross-site-scripting-via-shortcode-debug-parameter-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-2685
- https://tablepress.org/release-announcement-tablepress-3-1-3/
- https://wpscan.com/vulnerability/fdba1d77-a469-4ad5-bab2-8acfac83cf2c/
- https://avd.aliyun.com/detail?id=AVD-2025-2685
