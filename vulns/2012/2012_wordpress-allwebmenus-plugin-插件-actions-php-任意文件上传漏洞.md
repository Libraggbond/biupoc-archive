---
title: WordPress AllWebMenus Plugin 插件‘actions.php’ 任意文件上传漏洞
cve: ''
severity: 高危
type: 其他
vendor: wordpress
product: WordPress
published: '2012-02-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/E8grAjFr3SVYe3-1odI2YoJPjYhq19kUPfGrpJbg3w85pquRGRmcN405FLEf1dBe4AEhxr6rE_UJnFczNkLzDCtXqdrV6KjkK90k6jFSqI6QttSnHKUaa1I4496qvmRRp64gQn3vzCs
references:
- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-allwebmenus-wordpress-menu-actions-php-arbitrary-file-upload-1-1-8/
- https://www.exploit-db.com/exploits/18407
- https://exchange.xforce.ibmcloud.com/vulnerabilities/72640
- https://github.com/advisories/GHSA-4m7w-g6rc-g3w7
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/allwebmenus-wordpress-menu-plugin/allwebmenus-wordpress-menu-plugin-118-arbitrary-file-upload
- https://nvd.nist.gov/vuln/detail/CVE-2012-1010
- https://www.cve.org/CVERecord?id=CVE-2012-1010
- https://nvd.nist.gov/vuln/detail/CVE-2012-1011
- https://cve.imfht.com/detail/CVE-2012-1010
- https://www.cnvd.org.cn/flaw/show/CNVD-2012-9086
---

# WordPress AllWebMenus Plugin 插件‘actions.php’ 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/E8grAjFr3SVYe3-1odI2YoJPjYhq19kUPfGrpJbg3w85pquRGRmcN405FLEf1dBe4AEhxr6rE_UJnFczNkLzDCtXqdrV6KjkK90k6jFSqI6QttSnHKUaa1I4496qvmRRp64gQn3vzCs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：WordPress
- **收录日期**：2012-02-08
- **PoC 状态**：Not yet public

## 描述

WordPress的AllWebMenus插件1.1.9之前版本中存在任意文件上传漏洞，该漏洞源于对用户提供的数据未经正确过滤。攻击者可利用这些漏洞上传任意文件到受影响的计算机上，导致在受影响的应用程序上下文中执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.acunetix.com/vulnerabilities/web/wordpress-plugin-allwebmenus-wordpress-menu-actions-php-arbitrary-file-upload-1-1-8/
- https://www.exploit-db.com/exploits/18407
- https://exchange.xforce.ibmcloud.com/vulnerabilities/72640
- https://github.com/advisories/GHSA-4m7w-g6rc-g3w7
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/allwebmenus-wordpress-menu-plugin/allwebmenus-wordpress-menu-plugin-118-arbitrary-file-upload
- https://nvd.nist.gov/vuln/detail/CVE-2012-1010
- https://www.cve.org/CVERecord?id=CVE-2012-1010
- https://nvd.nist.gov/vuln/detail/CVE-2012-1011
- https://cve.imfht.com/detail/CVE-2012-1010
- https://www.cnvd.org.cn/flaw/show/CNVD-2012-9086
