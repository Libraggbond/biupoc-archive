---
title: WordPress MailCWP插件任意文件上传漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: wordpress
product: MailCWP
published: '2016-10-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ghFdCukCG9lxO4SmhagYPcWrMLFFTjBgujqEzBUsaBPC2hqn4aOxkXRMQA4iAkpG9_60zovWR_5z_t2S74GTcRUj7OqlmJ0
references:
- https://zone.ci/aliyun/ali_nvd/159946.html
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-mailcwp-arbitrary-file-upload-1-100/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/mailcwp/mailcwp-1100-arbitrary-file-upload-2
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-mailcwp-arbitrary-file-upload-1-99/
- https://www.openwall.com/lists/oss-security/2015/07/17/1
- https://www.vapidlabs.com/advisory.php?v=138
- https://really-simple-ssl.com/vulnerability/4fe2593e-5bef-4c95-9eb4-0a1983010f0e/
---

# WordPress MailCWP插件任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ghFdCukCG9lxO4SmhagYPcWrMLFFTjBgujqEzBUsaBPC2hqn4aOxkXRMQA4iAkpG9_60zovWR_5z_t2S74GTcRUj7OqlmJ0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：MailCWP
- **收录日期**：2016-10-06
- **PoC 状态**：Not yet public

## 描述

WordPress是WordPress软件基金会的一套使用PHP语言开发的博客平台，该平台支持在PHP和MySQL的服务器上架设个人博客网站。MailCWP是其中的一个邮件客户端插件。 Wordpress mailcwp插件1.99版本中存在远程文件上传漏洞。攻击者可利用该漏洞执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zone.ci/aliyun/ali_nvd/159946.html
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-mailcwp-arbitrary-file-upload-1-100/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/mailcwp/mailcwp-1100-arbitrary-file-upload-2
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-mailcwp-arbitrary-file-upload-1-99/
- https://www.openwall.com/lists/oss-security/2015/07/17/1
- https://www.vapidlabs.com/advisory.php?v=138
- https://really-simple-ssl.com/vulnerability/4fe2593e-5bef-4c95-9eb4-0a1983010f0e/
