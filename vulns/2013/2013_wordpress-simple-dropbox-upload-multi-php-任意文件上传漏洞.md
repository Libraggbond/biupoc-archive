---
title: WordPress Simple Dropbox Upload ‘multi.php’任意文件上传漏洞
cve: ''
severity: 中危
type: 其他
vendor: wordpress
product: WordPress
published: '2013-10-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/z8AxMX0J5kDz4wbVIv6_kLlhVfP7c5GcPh2DBpKQoBbhVurC-QNfh4om_euO9eIiTz9_Hj0WeLH2Z3Kup2u0Z2M1ThQ9cDh2AAFyyscS-8AHJ3B0ZjlUQTFR6MI0SUvXj28
references:
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-simple-dropbox-upload-arbitrary-file-upload-1-8-8/
- https://wpscan.com/vulnerability/2dbc713d-d725-4d09-83d6-d02a3ab264ca/
- https://www.cve.org/CVERecord?id=CVE-2013-5963
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/simple-dropbox-upload-form/simple-dropbox-upload-1881-arbitrary-file-upload
- https://www.threatquarters.com/cves/CVE-2013-5963
---

# WordPress Simple Dropbox Upload ‘multi.php’任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/z8AxMX0J5kDz4wbVIv6_kLlhVfP7c5GcPh2DBpKQoBbhVurC-QNfh4om_euO9eIiTz9_Hj0WeLH2Z3Kup2u0Z2M1ThQ9cDh2AAFyyscS-8AHJ3B0ZjlUQTFR6MI0SUvXj28) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：WordPress
- **收录日期**：2013-10-01
- **PoC 状态**：Not yet public

## 描述

WordPress是WordPress软件基金会的一套使用PHP语言开发的博客平台，该平台支持在PHP和MySQL的服务器上架设个人博客网站。Simple Dropbox Upload是其中的一个可同步本地文件的网络存储插件。 WordPress平台下的Simple Dropbox Upload插件1.8.8及之前版本中的multi.php脚本中存在无限制文件上传漏洞。远程攻击者可利用该漏洞通过上传可执行扩展名的文件，随后发送直接请求位于wp-content/uploads/wpdb/目录下的该文件进行访问，从而执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-simple-dropbox-upload-arbitrary-file-upload-1-8-8/
- https://wpscan.com/vulnerability/2dbc713d-d725-4d09-83d6-d02a3ab264ca/
- https://www.cve.org/CVERecord?id=CVE-2013-5963
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/simple-dropbox-upload-form/simple-dropbox-upload-1881-arbitrary-file-upload
- https://www.threatquarters.com/cves/CVE-2013-5963
