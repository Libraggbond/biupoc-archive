---
title: Wordpress 3dprint-lite admin-ajax.php 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: wordpress
product: WordPress
published: '2023-08-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/V_yC9jx5JA3DMcs-mxKu3ECYe9KTDtQRUAJ7DFMQS8lYAO-wGX8vEKHeE-i3MIU7r5IzPfSnksp_0jAvSiUvQdaEDIRXZI0pk7Qi8X6C8TgBIOYORdbW
references:
- https://wpscan.com/vulnerability/c46ecd0d-a132-4ad6-b936-8acde3a09282/
- https://www.exploit-db.com/exploits/50321
- https://nvd.nist.gov/vuln/detail/CVE-2021-4436
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/3dprint-lite/3dprint-lite-1915-arbitrary-file-upload
- https://www.invicti.com/web-application-vulnerabilities/wordpress-plugin-3dprint-lite-arbitrary-file-upload-1-9-1-4
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-3dprint-lite-arbitrary-file-upload-1-9-1-4/
- https://github.com/projectdiscovery/nuclei-templates/issues/5325
- https://thedfirreport.com/wp-content/uploads/2024/03/WordPress-Plugin-Exploit-Leads-to-Godzilla-Web-Shell-Discovery-New-CVE.pdf.pdf
- https://soc.cyber.wa.gov.au/advisories/20240311003-WordPress-Plugin-3Dprint-Lite-Critical-Vulnerability-/
---

# Wordpress 3dprint-lite admin-ajax.php 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/V_yC9jx5JA3DMcs-mxKu3ECYe9KTDtQRUAJ7DFMQS8lYAO-wGX8vEKHeE-i3MIU7r5IzPfSnksp_0jAvSiUvQdaEDIRXZI0pk7Qi8X6C8TgBIOYORdbW) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：WordPress
- **收录日期**：2023-08-19
- **PoC 状态**：Not yet public

## 描述

Wordpress插件的3dprint-lite 的AJAX操作没有任何授权，也不会检查上传的文件，允许未经身份验证的用户将任意文件上传到web服务器。不过有一个.htaccess，阻止在Apache等Web服务器上访问该文件，因此该漏洞的的利用存在一定的限制

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://wpscan.com/vulnerability/c46ecd0d-a132-4ad6-b936-8acde3a09282/
- https://www.exploit-db.com/exploits/50321
- https://nvd.nist.gov/vuln/detail/CVE-2021-4436
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/3dprint-lite/3dprint-lite-1915-arbitrary-file-upload
- https://www.invicti.com/web-application-vulnerabilities/wordpress-plugin-3dprint-lite-arbitrary-file-upload-1-9-1-4
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-3dprint-lite-arbitrary-file-upload-1-9-1-4/
- https://github.com/projectdiscovery/nuclei-templates/issues/5325
- https://thedfirreport.com/wp-content/uploads/2024/03/WordPress-Plugin-Exploit-Leads-to-Godzilla-Web-Shell-Discovery-New-CVE.pdf.pdf
- https://soc.cyber.wa.gov.au/advisories/20240311003-WordPress-Plugin-3Dprint-Lite-Critical-Vulnerability-/
