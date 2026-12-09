---
title: WordPress Powerplay Gallery插件任意文件上传漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: wordpress
product: WordPress
published: '2015-08-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/c4rF0JVWu1c3F71dav1klcI4C62xI9yTWXlOUBAKciIIt3oBpzMO3Ha5gquOXD9i6_0Dl8vsNhsYIdrf5OSV3LyZsXR8lWPbWiaABwvEHCO1
references:
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-powerplaygallery/powerplay-gallery-33-arbitrary-file-upload
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-powerplay-gallery-upload-php-arbitrary-file-upload-3-2/
- https://nvd.nist.gov/vuln/detail/CVE-2015-5682
- https://seclists.org/fulldisclosure/2015/Jul/64
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-powerplay-gallery-multiple-vulnerabilities-3-3/
- https://wpscan.com/vulnerability/26343af5-435a-48c3-bc7a-2fd68f979813/
- https://zone.ci/aliyun/ali_nvd/148346.html
- https://avd.aliyun.com/detail?id=AVD-2015-5682
- https://nvd.nist.gov/vuln/detail/CVE-2015-5599
---

# WordPress Powerplay Gallery插件任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/c4rF0JVWu1c3F71dav1klcI4C62xI9yTWXlOUBAKciIIt3oBpzMO3Ha5gquOXD9i6_0Dl8vsNhsYIdrf5OSV3LyZsXR8lWPbWiaABwvEHCO1) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：WordPress
- **收录日期**：2015-08-18
- **PoC 状态**：Not yet public

## 描述

WordPress是WordPress软件基金会的一套使用PHP语言开发的博客平台，该平台支持在PHP和MySQL的服务器上架设个人博客网站。Powerplay Gallery是其中的一个用于展示图片的画廊插件。 WordPress Powerplay Gallery插件3.3版本的upload.php脚本中存在任意文件上传漏洞。远程攻击者可通过上传可执行文件，并发送直接的请求访问该文件利用该漏洞执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-powerplaygallery/powerplay-gallery-33-arbitrary-file-upload
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-powerplay-gallery-upload-php-arbitrary-file-upload-3-2/
- https://nvd.nist.gov/vuln/detail/CVE-2015-5682
- https://seclists.org/fulldisclosure/2015/Jul/64
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-powerplay-gallery-multiple-vulnerabilities-3-3/
- https://wpscan.com/vulnerability/26343af5-435a-48c3-bc7a-2fd68f979813/
- https://zone.ci/aliyun/ali_nvd/148346.html
- https://avd.aliyun.com/detail?id=AVD-2015-5682
- https://nvd.nist.gov/vuln/detail/CVE-2015-5599
