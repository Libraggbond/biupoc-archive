---
title: Drupal Avatar Uploader模块任意文件上传漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: drupal
product: Drupal
published: '2015-02-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/s09CfpMu93bnSPG0aFJxKBvI--0GuOGg8YwOD42SP5Aqj2oV0d8Gaxh_Ba33a7Tu0l1Ox4JHKwbmetoPG7ulcQzIFBZLdsoKkflQkzW_FQ
references:
- https://www.exploit-db.com/exploits/44501
- https://www.drupal.org/project/avatar_uploader/issues/2957966
- https://avd.aliyun.com/detail?id=AVD-2022-50957
- https://www.vulncheck.com/advisories/drupal-avatar-uploader-7-x-beta8-reflected-xss
- https://github.com/advisories/GHSA-5wqc-2q4r-vhrf
- https://cvefeed.io/vuln/detail/CVE-2022-50957
- https://www.drupal.org/project/avatar_uploader
- https://nvd.nist.gov/vuln/detail/CVE-2018-9205
---

# Drupal Avatar Uploader模块任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/s09CfpMu93bnSPG0aFJxKBvI--0GuOGg8YwOD42SP5Aqj2oV0d8Gaxh_Ba33a7Tu0l1Ox4JHKwbmetoPG7ulcQzIFBZLdsoKkflQkzW_FQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Drupal
- **收录日期**：2015-02-26
- **PoC 状态**：Not yet public

## 描述

Drupal是Drupal社区所维护的一套用PHP语言开发的免费、开源的内容管理系统。Avatar Uploader是其中的一个用于实现上传用户图片功能的模块。 Drupal Avatar Uploader模块6.x-1.3之前版本中存在任意文件上传漏洞。远程攻击者可通过上传并访问带有PHP扩展的文件利用该漏洞执行任意PHP代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/44501
- https://www.drupal.org/project/avatar_uploader/issues/2957966
- https://avd.aliyun.com/detail?id=AVD-2022-50957
- https://www.vulncheck.com/advisories/drupal-avatar-uploader-7-x-beta8-reflected-xss
- https://github.com/advisories/GHSA-5wqc-2q4r-vhrf
- https://cvefeed.io/vuln/detail/CVE-2022-50957
- https://www.drupal.org/project/avatar_uploader
- https://nvd.nist.gov/vuln/detail/CVE-2018-9205
