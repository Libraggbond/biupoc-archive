---
title: WordPress ‘MM Forms Community’ 插件‘doajaxfileupload.php’ 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: wordpress
product: WordPress
published: '2012-06-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bduxVTyDPeWj5I6Ru2bqM0prEGIC29QFliatwj0Yz9GvLf5LqwkAYgUg2hd4lSyKlaljNaf-hsXjIi2rW-O14UZmq-eokZVm088WJzfJhj8AFW-B9hbAzRJRuMtfhy8CGAzwpsvtR2ixwFwT8bdM8Zbtyw
references:
- https://nvd.nist.gov/vuln/detail/CVE-2012-3574
- https://www.exploit-db.com/exploits/18997
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-mm-forms-community-doajaxfileupload-php-arbitrary-file-upload-2-2-6/
- https://wpscan.com/vulnerability/d63ee057-6b4e-4ffc-9fbf-76c2c9ca20cc/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/mm-forms-community/mm-forms-community-226-arbitrary-file-upload
- https://cve.imfht.com/detail/CVE-2012-3574
---

# WordPress ‘MM Forms Community’ 插件‘doajaxfileupload.php’ 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bduxVTyDPeWj5I6Ru2bqM0prEGIC29QFliatwj0Yz9GvLf5LqwkAYgUg2hd4lSyKlaljNaf-hsXjIi2rW-O14UZmq-eokZVm088WJzfJhj8AFW-B9hbAzRJRuMtfhy8CGAzwpsvtR2ixwFwT8bdM8Zbtyw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：WordPress
- **收录日期**：2012-06-16
- **PoC 状态**：Not yet public

## 描述

WordPress的MM Forms Community插件中存在任意文件上传漏洞，该漏洞源于应用程序对用户提供的输入未经充分过滤。攻击者可利用该漏洞在Web服务器进程上下文中上传并运行任意PHP代码，这可能有助于未授权访问或权限提升，也可能执行其他的攻击。MM Forms Community 2.2.5和2.2.6版本中存在该漏洞，其他版本也可能受到影响。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2012-3574
- https://www.exploit-db.com/exploits/18997
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-mm-forms-community-doajaxfileupload-php-arbitrary-file-upload-2-2-6/
- https://wpscan.com/vulnerability/d63ee057-6b4e-4ffc-9fbf-76c2c9ca20cc/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/mm-forms-community/mm-forms-community-226-arbitrary-file-upload
- https://cve.imfht.com/detail/CVE-2012-3574
