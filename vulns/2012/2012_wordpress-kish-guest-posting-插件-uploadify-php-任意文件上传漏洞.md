---
title: WordPress ‘Kish Guest Posting’ 插件 ‘uploadify.php’ 任意文件上传漏洞
cve: ''
severity: 中危
type: 其他
vendor: wordpress
product: WordPress
published: '2012-10-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/iQjlRJgZdCijJPa76GZRaw9HLvlDtLNS2y9xFXn0rNP105ddxDVxDpwVL69oMRh-E5OyJ0qBLjDVtLoqoVl8P_xpjgcboS8mhjoWjkVg3aKGVYX5cMJFgyd1mkfRRD3FXVy8drs3pKdrRvfQ
references:
- https://www.exploit-db.com/exploits/18412
- https://nvd.nist.gov/vuln/detail/CVE-2012-5318
- https://nvd.nist.gov/vuln/detail/CVE-2012-1125
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-kish-guest-posting-uploadify-php-arbitrary-file-upload-1-2/
- https://karmainsecurity.com/vuln-78
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/kish-guest-posting/kish-guest-posting-12-unauthenticated-arbitrary-file-upload
- https://www.cvedetails.com/cve/CVE-2012-1125/
- https://www.invicti.com/web-application-vulnerabilities/wordpress-plugin-kish-guest-posting-uploadify-php-arbitrary-file-upload-1-2
- https://seclists.org/oss-sec/2012/q1/571
- https://access.redhat.com/security/cve/cve-2012-5318
---

# WordPress ‘Kish Guest Posting’ 插件 ‘uploadify.php’ 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iQjlRJgZdCijJPa76GZRaw9HLvlDtLNS2y9xFXn0rNP105ddxDVxDpwVL69oMRh-E5OyJ0qBLjDVtLoqoVl8P_xpjgcboS8mhjoWjkVg3aKGVYX5cMJFgyd1mkfRRD3FXVy8drs3pKdrRvfQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：WordPress
- **收录日期**：2012-10-09
- **PoC 状态**：Not yet public

## 描述

WordPress的Kish Guest Posting插件1.2之前版本中的uploadify/scripts/uploadify.php中存在任意文件上传漏洞，该漏洞源于应用程序对用户提供的输入未经充分过滤。攻击者可利用该漏洞上传任意文件到受影响的计算机，这将导致在受影响的应用程序上下文中执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/18412
- https://nvd.nist.gov/vuln/detail/CVE-2012-5318
- https://nvd.nist.gov/vuln/detail/CVE-2012-1125
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-kish-guest-posting-uploadify-php-arbitrary-file-upload-1-2/
- https://karmainsecurity.com/vuln-78
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/kish-guest-posting/kish-guest-posting-12-unauthenticated-arbitrary-file-upload
- https://www.cvedetails.com/cve/CVE-2012-1125/
- https://www.invicti.com/web-application-vulnerabilities/wordpress-plugin-kish-guest-posting-uploadify-php-arbitrary-file-upload-1-2
- https://seclists.org/oss-sec/2012/q1/571
- https://access.redhat.com/security/cve/cve-2012-5318
