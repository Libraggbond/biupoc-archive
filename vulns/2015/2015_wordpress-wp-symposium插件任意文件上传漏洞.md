---
title: WordPress WP Symposium插件任意文件上传漏洞
cve: ''
severity: 中危
type: 其他
vendor: wordpress
product: WordPress
published: '2015-01-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CNh5eqvHLfR_u6-sh6UzGWNaYD9yBcuGwGtP6qjUx2ybExdT1viAckElm00_wkDMfyS_EBwN0h_-i94v0uHusW3vqqmufIfAN8jbeg
references:
- https://www.exploit-db.com/exploits/35543
- https://nvd.nist.gov/vuln/detail/CVE-2014-10021
- https://www.cnvd.org.cn/flaw/show/CNVD-2011-5493
- https://www.tenable.com/plugins/nessus/105372
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-symposium/wp-symposium-1411-arbitrary-file-upload
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-wp-symposium-arbitrary-file-upload-14-11/
- https://wpscan.com/vulnerability/2e454393-a36d-4b24-9b9e-603f5efddfb0/
- https://avd.aliyun.com/detail?id=AVD-2014-10021
- https://www.linuxidc.com/Linux/2014-12/110830.htm
- https://www.tenablecloud.cn/plugins/nessus/105372
---

# WordPress WP Symposium插件任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CNh5eqvHLfR_u6-sh6UzGWNaYD9yBcuGwGtP6qjUx2ybExdT1viAckElm00_wkDMfyS_EBwN0h_-i94v0uHusW3vqqmufIfAN8jbeg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：WordPress
- **收录日期**：2015-01-13
- **PoC 状态**：Not yet public

## 描述

WordPress是WordPress软件基金会的一套使用PHP语言开发的博客平台，该平台支持在PHP和MySQL的服务器上架设个人博客网站。WP Symposium是其中的一个社交网络插件。 WordPress WP Symposium插件14.11版本中的UploadHandler.php脚本存在任意文件上传漏洞。远程攻击者可通过上传可执行的扩展文件，然后向server/php/目录下的该文发送直接请求利用该漏洞执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/35543
- https://nvd.nist.gov/vuln/detail/CVE-2014-10021
- https://www.cnvd.org.cn/flaw/show/CNVD-2011-5493
- https://www.tenable.com/plugins/nessus/105372
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/wp-symposium/wp-symposium-1411-arbitrary-file-upload
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-wp-symposium-arbitrary-file-upload-14-11/
- https://wpscan.com/vulnerability/2e454393-a36d-4b24-9b9e-603f5efddfb0/
- https://avd.aliyun.com/detail?id=AVD-2014-10021
- https://www.linuxidc.com/Linux/2014-12/110830.htm
- https://www.tenablecloud.cn/plugins/nessus/105372
