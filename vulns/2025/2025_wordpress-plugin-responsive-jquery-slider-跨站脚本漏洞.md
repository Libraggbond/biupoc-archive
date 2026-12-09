---
title: WordPress plugin Responsive jQuery Slider 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2025-01-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TEJhXoWK59N33UX9q7LdrP3MH-L0ErsygawhoaYwT7FQ62AGyE2SFEk7YmOhW2FY64DDSK6sjrLnBGUS9Rn09CT5dNAwJpef4tYaUhWT2DDnYChefLwL
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-22798
- https://patchstack.com/database/wordpress/plugin/responsive-jquery-slider/vulnerability/wordpress-responsive-jquery-slider-plugin-1-1-1-cross-site-scripting-xss-vulnerability
- https://github.com/advisories/GHSA-qqwq-vvqh-jq2g
- https://wpscan.com/vulnerability/b5bd2d35-657a-4738-93b6-5223bda28cce/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/responsive-jquery-slider
- https://solidwp.com/blog/wordpress-vulnerability-report-january-15-2025/
---

# WordPress plugin Responsive jQuery Slider 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TEJhXoWK59N33UX9q7LdrP3MH-L0ErsygawhoaYwT7FQ62AGyE2SFEk7YmOhW2FY64DDSK6sjrLnBGUS9Rn09CT5dNAwJpef4tYaUhWT2DDnYChefLwL) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2025-01-17
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Responsive jQuery Slider 1.1.1版本及之前版本存在跨站脚本漏洞，该漏洞源于在网页生成期间输入中和不当。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-22798
- https://patchstack.com/database/wordpress/plugin/responsive-jquery-slider/vulnerability/wordpress-responsive-jquery-slider-plugin-1-1-1-cross-site-scripting-xss-vulnerability
- https://github.com/advisories/GHSA-qqwq-vvqh-jq2g
- https://wpscan.com/vulnerability/b5bd2d35-657a-4738-93b6-5223bda28cce/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/responsive-jquery-slider
- https://solidwp.com/blog/wordpress-vulnerability-report-january-15-2025/
