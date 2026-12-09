---
title: OwnCloud Server 未授权访问漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: ownCloud Server
published: '2015-10-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/hGxD6GFgRa-3VY-ln14_evlj03EfMqfkidU_bHz2ApGS0w9RY12PWS6mxmKjykaN_7DBmeAsxGvPPb_60M7KZA
references:
- https://owncloud.com/security/
- https://www.tenablecloud.cn/plugins/nessus/189276
- https://nvd.nist.gov/vuln/detail/CVE-2023-49105
- https://owncloud.com/security-advisories/webdav-api-authentication-bypass-using-pre-signed-urls/
- https://www.cnvd.org.cn/flaw/show/CNVD-2014-08656
- https://avd.aliyun.com/detail?id=AVD-2015-6670
- https://www.anquanke.com/post/id/291496
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/ownCloud-graphapi-%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E-CVE-2023-49103.md
- https://www.cnblogs.com/lcword/p/18004386
- https://zone.ci/aliyun/ali_nvd/188109.html
---

# OwnCloud Server 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hGxD6GFgRa-3VY-ln14_evlj03EfMqfkidU_bHz2ApGS0w9RY12PWS6mxmKjykaN_7DBmeAsxGvPPb_60M7KZA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：ownCloud Server
- **收录日期**：2015-10-26
- **PoC 状态**：Not yet public

## 描述

ownCloud是德国ownCloud公司的一套免费且开源的个人云存储解决方案，它提供文件管理、音乐存储、日历等功能。ownCloud server是一个服务器版。 OwnCloud Server中存在安全漏洞，该漏洞源于程序没有正确检查日历的所有权。远程攻击者可借助apps/calendar/export.php脚本的‘calid’参数利用该漏洞读取任意日历。以下版本受到影响：OwnCloud Server 7.0.8之前版本，8.0.6之前8.0.x版本，8.1.1之前8.1.x版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://owncloud.com/security/
- https://www.tenablecloud.cn/plugins/nessus/189276
- https://nvd.nist.gov/vuln/detail/CVE-2023-49105
- https://owncloud.com/security-advisories/webdav-api-authentication-bypass-using-pre-signed-urls/
- https://www.cnvd.org.cn/flaw/show/CNVD-2014-08656
- https://avd.aliyun.com/detail?id=AVD-2015-6670
- https://www.anquanke.com/post/id/291496
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/ownCloud-graphapi-%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E-CVE-2023-49103.md
- https://www.cnblogs.com/lcword/p/18004386
- https://zone.ci/aliyun/ali_nvd/188109.html
