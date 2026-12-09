---
title: WordPress Complete Gallery Manager插件‘upload-images.php’任意文件上传漏洞
cve: ''
severity: 中危
type: 其他
vendor: wordpress
product: WordPress
published: '2013-10-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vOGEVV5FlP06hrzF3EQnUI5LDj_JE2XvFcOZVCulSXQ15GkhfHb4Q55dl-Aansz5iEtCduGLnvU5ett-k-48CzR5n_9vJHoagqBH98wfdViuMHjqHV7tBQoXcbH_9Nr17ZTGiBlFhMc01GUzhN8bWQ
references:
- https://www.cnblogs.com/security4399/p/3337906.html
- https://www.51cto.com/article/414746.html
- https://www.wordpress.la/manager-2710.html
- https://www.zixuephp.com/wzht/webanquan/20150417_31079.html
- https://www.exploit-db.com/exploits/28377
- https://nvd.nist.gov/vuln/detail/CVE-2013-5962
- https://wpscan.com/vulnerability/a04a07e8-15ce-4780-9be6-7d609d2632f3/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/complete-gallery-manager/complete-gallery-manager-333-arbitrary-file-upload
- https://www.cve.org/CVERecord?id=CVE-2013-5962
---

# WordPress Complete Gallery Manager插件‘upload-images.php’任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vOGEVV5FlP06hrzF3EQnUI5LDj_JE2XvFcOZVCulSXQ15GkhfHb4Q55dl-Aansz5iEtCduGLnvU5ett-k-48CzR5n_9vJHoagqBH98wfdViuMHjqHV7tBQoXcbH_9Nr17ZTGiBlFhMc01GUzhN8bWQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：WordPress
- **收录日期**：2013-10-01
- **PoC 状态**：Not yet public

## 描述

WordPress是WordPress软件基金会的一套使用PHP语言开发的博客平台，该平台支持在PHP和MySQL的服务器上架设个人博客网站。Complete Gallery Manager是其中的一个图片管理插件。 WordPress平台下的Complete Gallery Manager插件3.3.3 rev39177及之前版本中的frames/upload-images.php脚本中存在无限制文件上传漏洞。远程攻击者可利用该漏洞通过上传可执行扩展名的文件，随后发送直接请求位于wp-content/[year]/[month]/目录下的该文件进行访问，从而执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/security4399/p/3337906.html
- https://www.51cto.com/article/414746.html
- https://www.wordpress.la/manager-2710.html
- https://www.zixuephp.com/wzht/webanquan/20150417_31079.html
- https://www.exploit-db.com/exploits/28377
- https://nvd.nist.gov/vuln/detail/CVE-2013-5962
- https://wpscan.com/vulnerability/a04a07e8-15ce-4780-9be6-7d609d2632f3/
- https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/complete-gallery-manager/complete-gallery-manager-333-arbitrary-file-upload
- https://www.cve.org/CVERecord?id=CVE-2013-5962
