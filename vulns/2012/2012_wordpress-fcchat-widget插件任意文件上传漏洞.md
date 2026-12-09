---
title: WordPress FCChat Widget插件任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: wordpress
product: WordPress
published: '2012-06-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3mBNJ4dhfsDwsgLeDa3K-dqaSYeCouKBPvgqC10OfqKb6_eGp-tpDtR318cT_MmrX_hLstO9uS9dvED2_YElnKZcnvQYP8MtmgGH8wE
references:
- https://nvd.nist.gov/vuln/detail/CVE-2012-3578
- https://cve.imfht.com/detail/CVE-2012-3578
- https://www.invicti.com/web-application-vulnerabilities/wordpress-plugin-fcchat-widget-upload-php-arbitrary-file-upload-2-2-13-1
- https://wpscan.com/vulnerability/1a9a7a2b-ef0b-44d1-bc79-eadc015e9e94/
- https://patchstack.com/database/wordpress/plugin/fcchat/vulnerability/wordpress-fcchat-widget-plugin-2-2-x-arbitrary-file-upload
- https://exchange.xforce.ibmcloud.com/vulnerabilities/76123
- https://www.wordfence.com/threat-intel/vulnerabilities/id/d8e849fb-76e0-427a-8e05-d340add1c150
- https://app.opencve.io/cve/?vendor=wordpress&product=fcchat_widget
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-fcchat-widget-upload-php-arbitrary-file-upload-2-2-13-1/
---

# WordPress FCChat Widget插件任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3mBNJ4dhfsDwsgLeDa3K-dqaSYeCouKBPvgqC10OfqKb6_eGp-tpDtR318cT_MmrX_hLstO9uS9dvED2_YElnKZcnvQYP8MtmgGH8wE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：WordPress
- **收录日期**：2012-06-17
- **PoC 状态**：Not yet public

## 描述

WordPress FCChat Widget插件中存在任意文件上传漏洞，该漏洞源于应用程序对用户提供的输入未经充分验证。攻击者可利用该漏洞上传任意文件到受影响计算机，可能导致在受影响应用程序上下文中执行任意代码。WordPress FCChat Widget插件2.2.12.2版本至2.2.13.1版本中存在该漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2012-3578
- https://cve.imfht.com/detail/CVE-2012-3578
- https://www.invicti.com/web-application-vulnerabilities/wordpress-plugin-fcchat-widget-upload-php-arbitrary-file-upload-2-2-13-1
- https://wpscan.com/vulnerability/1a9a7a2b-ef0b-44d1-bc79-eadc015e9e94/
- https://patchstack.com/database/wordpress/plugin/fcchat/vulnerability/wordpress-fcchat-widget-plugin-2-2-x-arbitrary-file-upload
- https://exchange.xforce.ibmcloud.com/vulnerabilities/76123
- https://www.wordfence.com/threat-intel/vulnerabilities/id/d8e849fb-76e0-427a-8e05-d340add1c150
- https://app.opencve.io/cve/?vendor=wordpress&product=fcchat_widget
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-fcchat-widget-upload-php-arbitrary-file-upload-2-2-13-1/
