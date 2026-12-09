---
title: WordPress MStore API 插件存在任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: wordpress
product: WordPress
published: '2023-03-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Uxq7vn_cfH9WRrssX7nYe3TlhiOkpkkJddIEhBWi5J__ATCok3BMIMcFZcLjO8-_-u_9KU7upHC7p3KxL07mLEhRwzdgdkbod5p9Rzv21eSFDHa2
references:
- https://www.vulncheck.com/advisories/wordpress-mstore-api-arbitrary-file-upload
- https://nvd.nist.gov/vuln/detail/CVE-2021-47933
- https://www.exploit-db.com/exploits/50379
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-29439
- https://www.sherlockforensics.com/blog/2026-05-10-cve-2021-47933.html
- https://github.com/advisories/GHSA-5c3p-jrjh-vwpm
- https://cve.imfht.com/detail/CVE-2021-47933
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-mstore-api-create-native-android-ios-apps-on-the-cloud-arbitrary-file-upload-3-4-4/
---

# WordPress MStore API 插件存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Uxq7vn_cfH9WRrssX7nYe3TlhiOkpkkJddIEhBWi5J__ATCok3BMIMcFZcLjO8-_-u_9KU7upHC7p3KxL07mLEhRwzdgdkbod5p9Rzv21eSFDHa2) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：WordPress
- **收录日期**：2023-03-27
- **PoC 状态**：Not yet public

## 描述

WordPress是一款建立网站、博客或应用程序的开源软件，MStore API是WordPress的一款插件。 Wordpress MStore API 插件 2.0.6 版本存在文件上传漏洞，攻击者可通过该漏洞直接上传一个webshell到服务器上，获取服务器权限，进⽽控制整个web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.vulncheck.com/advisories/wordpress-mstore-api-arbitrary-file-upload
- https://nvd.nist.gov/vuln/detail/CVE-2021-47933
- https://www.exploit-db.com/exploits/50379
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-29439
- https://www.sherlockforensics.com/blog/2026-05-10-cve-2021-47933.html
- https://github.com/advisories/GHSA-5c3p-jrjh-vwpm
- https://cve.imfht.com/detail/CVE-2021-47933
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-mstore-api-create-native-android-ios-apps-on-the-cloud-arbitrary-file-upload-3-4-4/
