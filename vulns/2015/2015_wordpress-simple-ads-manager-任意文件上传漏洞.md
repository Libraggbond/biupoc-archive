---
title: WordPress Simple Ads Manager 任意文件上传漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: wordpress
product: WordPress
published: '2015-04-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/cgJspe4-QzV8rOfp_LTzYG4eBTWN12yBJIY1xf6APyqLZGHvST76mrs0EVhjOC52t7HkPybTP7L54TVArtaWzWRNOaEZIp0hgVXP6fBE_I4
references:
- https://www.exploit-db.com/exploits/36614
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-simple-ads-manager-arbitrary-file-upload-2-5-94/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/simple-ads-manager/simple-ads-manager-2594-arbitrary-file-upload
- https://www.cve.org/CVERecord?id=CVE-2015-2825
- https://wpscan.com/vulnerability/89f75c74-4126-467b-aadd-04b1c1bbc941/
- https://pentest-tools.com/vulnerabilities-exploits/wordpress-simple-ads-manager-plugin-file-upload-vulnerability_11471
---

# WordPress Simple Ads Manager 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cgJspe4-QzV8rOfp_LTzYG4eBTWN12yBJIY1xf6APyqLZGHvST76mrs0EVhjOC52t7HkPybTP7L54TVArtaWzWRNOaEZIp0hgVXP6fBE_I4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：WordPress
- **收录日期**：2015-04-21
- **PoC 状态**：Not yet public

## 描述

WordPress是WordPress软件基金会的一套使用PHP语言开发的博客平台，该平台支持在PHP和MySQL的服务器上架设个人博客网站。Simple Ads Manager是其中的一个用于管理广告的插件。 WordPress Simple Ads Manager插件2.5.96之前版本的sam-ajax-admin.php文件中存在任意文件上传漏洞。远程攻击者可通过上传可执行文件，并发送直接的请求访问该文件利用该漏洞执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/36614
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-simple-ads-manager-arbitrary-file-upload-2-5-94/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/simple-ads-manager/simple-ads-manager-2594-arbitrary-file-upload
- https://www.cve.org/CVERecord?id=CVE-2015-2825
- https://wpscan.com/vulnerability/89f75c74-4126-467b-aadd-04b1c1bbc941/
- https://pentest-tools.com/vulnerabilities-exploits/wordpress-simple-ads-manager-plugin-file-upload-vulnerability_11471
