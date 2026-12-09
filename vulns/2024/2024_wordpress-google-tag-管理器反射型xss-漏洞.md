---
title: Wordpress Google Tag 管理器反射型XSS 漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: WordPress
published: '2024-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2_EB3dD2JwAlDHzgFYni17uMTXmC_SiLsBEplPqN6KrdLe_yDa4292s103pOn7c5ua1LtQY909lpYiIYTXgT1TAFlg2Q_mbeJbdzlQ
references:
- https://nvd.nist.gov/vuln/detail/CVE-2022-1707
- https://www.sentinelone.com/vulnerability-database/cve-2022-1707/
- https://wpscan.com/vulnerability/b5384be3-91c0-45e8-ae03-0188be12bc09/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/duracelltomi-google-tag-manager/google-tag-manager-for-wordpress-gtm4wp-1151-stored-cross-site-scripting-via-content-element-id
- https://patchstack.com/database/wordpress/plugin/duracelltomi-google-tag-manager/vulnerability/wordpress-gtm4wp-plugin-1-15-1-authenticated-stored-cross-site-scripting-xss-vulnerability
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-vdz-google-analytics-or-google-tag-manager-gtm-cross-site-scripting-1-5-5/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/duracelltomi-google-tag-manager
---

# Wordpress Google Tag 管理器反射型XSS 漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2_EB3dD2JwAlDHzgFYni17uMTXmC_SiLsBEplPqN6KrdLe_yDa4292s103pOn7c5ua1LtQY909lpYiIYTXgT1TAFlg2Q_mbeJbdzlQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：WordPress
- **收录日期**：2024-02-22
- **PoC 状态**：Not yet public

## 描述

WordPress Google Tag 管理器 WordPress 插件 中存在了一个反射的跨站点脚本漏洞。此漏洞是由于应用程序对站点搜索请求的验证不足导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2022-1707
- https://www.sentinelone.com/vulnerability-database/cve-2022-1707/
- https://wpscan.com/vulnerability/b5384be3-91c0-45e8-ae03-0188be12bc09/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/duracelltomi-google-tag-manager/google-tag-manager-for-wordpress-gtm4wp-1151-stored-cross-site-scripting-via-content-element-id
- https://patchstack.com/database/wordpress/plugin/duracelltomi-google-tag-manager/vulnerability/wordpress-gtm4wp-plugin-1-15-1-authenticated-stored-cross-site-scripting-xss-vulnerability
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-vdz-google-analytics-or-google-tag-manager-gtm-cross-site-scripting-1-5-5/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/duracelltomi-google-tag-manager
