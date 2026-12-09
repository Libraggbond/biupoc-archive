---
title: WordPress plugin SurveyJS 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2025-05-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7oPykbpHEsOGEdsGqu7O3jq6SdCmX4NbbNMYhSCOlZdxQAT6BjWhZPIrmXh4tRv67HVqYRNPmd_EBc6Uuy89X-vl58vdp8A
references:
- https://patchstack.com/database/wordpress/plugin/surveyjs/vulnerability/wordpress-surveyjs-drag-drop-form-builder-plugin-2-5-3-unauthenticated-stored-cross-site-scripting-vulnerability
- https://wpscan.com/vulnerability/81277842-00b7-463e-a11d-ff4a28f87ae0/
- https://nvd.nist.gov/vuln/detail/CVE-2026-2440
- https://www.cvedetails.com/cve/CVE-2025-3815/
- https://patchstack.com/database/wordpress/plugin/surveyjs/vulnerability/wordpress-surveyjs-plugin-1-12-20-cross-site-scripting-xss-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-32167
- https://wpscan.com/vulnerability/9b3ea306-f53b-4678-b43d-d03cbd0690e4/
- https://www.cve.org/CVERecord?id=CVE-2025-32167
- https://freshysites.com/security-bulletins/wordpress-security-bulletin-surveyjs-plugin-vulnerability-cve-2026-2440/
- https://surveyjs.io/vulnerability-management-policy
---

# WordPress plugin SurveyJS 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7oPykbpHEsOGEdsGqu7O3jq6SdCmX4NbbNMYhSCOlZdxQAT6BjWhZPIrmXh4tRv67HVqYRNPmd_EBc6Uuy89X-vl58vdp8A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2025-05-05
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin SurveyJS 1.12.32及之前版本存在跨站脚本漏洞，该漏洞源于对参数id的输入清理和输出转义不足，可能导致存储型跨站脚本攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://patchstack.com/database/wordpress/plugin/surveyjs/vulnerability/wordpress-surveyjs-drag-drop-form-builder-plugin-2-5-3-unauthenticated-stored-cross-site-scripting-vulnerability
- https://wpscan.com/vulnerability/81277842-00b7-463e-a11d-ff4a28f87ae0/
- https://nvd.nist.gov/vuln/detail/CVE-2026-2440
- https://www.cvedetails.com/cve/CVE-2025-3815/
- https://patchstack.com/database/wordpress/plugin/surveyjs/vulnerability/wordpress-surveyjs-plugin-1-12-20-cross-site-scripting-xss-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-32167
- https://wpscan.com/vulnerability/9b3ea306-f53b-4678-b43d-d03cbd0690e4/
- https://www.cve.org/CVERecord?id=CVE-2025-32167
- https://freshysites.com/security-bulletins/wordpress-security-bulletin-surveyjs-plugin-vulnerability-cve-2026-2440/
- https://surveyjs.io/vulnerability-management-policy
