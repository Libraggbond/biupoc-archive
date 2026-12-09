---
title: WordPress OptimizePress主题‘media-upload.php’任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: wordpress
product: WordPress
published: '2013-12-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/rknp4N81X1GezUkExtryFCski6OU8Cta3c7QyqLy1WOG2GWoNCaOspXY04gBln6h33-xH-CrAPw257OFNRHmk5hFnkRxkJGDB1LTNc_H_KUnGdQCfVJBQ8eScJlDdcANT1dp
references:
- https://wpscan.com/vulnerability/dc9ea90a-f73b-4dfe-9a78-766da8b10967/
- https://www.rapid7.com/db/modules/exploit/unix/webapp/wp_optimizepress_upload/
- https://www.invicti.com/web-application-vulnerabilities/wordpress-optimizepress-unrestricted-file-upload
- https://www.wordfence.com/threat-intel/vulnerabilities/id/b8eeeed6-bb8c-47d3-afa5-84eb7ed2c971
- https://blog.sucuri.net/2013/12/wordpress-optimizepress-theme-file-upload-vulnerability.html
- https://wptavern.com/wordpress-theme-optimizepress-contains-security-vulnerability
- https://cert.az/en/news/2014/thousands-of-websites-infected-via-vulnerability-in-wordpress-optimizepress-theme
- https://nvd.nist.gov/vuln/detail/CVE-2013-7102
- https://www.cnblogs.com/security4399/p/3479433.html
- https://seclists.org/fulldisclosure/2013/Dec/127
---

# WordPress OptimizePress主题‘media-upload.php’任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rknp4N81X1GezUkExtryFCski6OU8Cta3c7QyqLy1WOG2GWoNCaOspXY04gBln6h33-xH-CrAPw257OFNRHmk5hFnkRxkJGDB1LTNc_H_KUnGdQCfVJBQ8eScJlDdcANT1dp) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：WordPress
- **收录日期**：2013-12-24
- **PoC 状态**：Not yet public

## 描述

WordPress是WordPress软件基金会的一套使用PHP语言开发的博客平台，该平台支持在PHP和MySQL的服务器上架设个人博客网站。OptimizePress Theme是其中的一个网络营销主题。 WordPress的OptimizePress主题1.60及之前的版本中的lib/admin/media-upload.php，lib/admin/media-upload-lncthumb.php，lib/admin/media-upload-sq_button.php文件中存在未限制文件上传漏洞。远程攻击者可通过利用该漏洞上传可执行扩展文件，通过访问wp-content/uploads/optpress/images_comingsoon目录，wp-content/uploads/optpress/images_lncthumbs目录，或wp-content/uploads/optpress/images_optbuttons目录中的文件执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://wpscan.com/vulnerability/dc9ea90a-f73b-4dfe-9a78-766da8b10967/
- https://www.rapid7.com/db/modules/exploit/unix/webapp/wp_optimizepress_upload/
- https://www.invicti.com/web-application-vulnerabilities/wordpress-optimizepress-unrestricted-file-upload
- https://www.wordfence.com/threat-intel/vulnerabilities/id/b8eeeed6-bb8c-47d3-afa5-84eb7ed2c971
- https://blog.sucuri.net/2013/12/wordpress-optimizepress-theme-file-upload-vulnerability.html
- https://wptavern.com/wordpress-theme-optimizepress-contains-security-vulnerability
- https://cert.az/en/news/2014/thousands-of-websites-infected-via-vulnerability-in-wordpress-optimizepress-theme
- https://nvd.nist.gov/vuln/detail/CVE-2013-7102
- https://www.cnblogs.com/security4399/p/3479433.html
- https://seclists.org/fulldisclosure/2013/Dec/127
