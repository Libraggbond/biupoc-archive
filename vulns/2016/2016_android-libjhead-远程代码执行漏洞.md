---
title: Android libjhead 远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: Android libjhead
published: '2016-08-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ztXIQIuqhCwBAXBB9HY-CyyHXe8Rq1_6AiBKRJgLx091WW1GLmjaEwcM64qGW-WedK-SaPWcuOVZxvMqHPtm9df420Y
references:
- https://source.android.com/docs/security/bulletin/2016-08-01
- https://nvd.nist.gov/vuln/detail/CVE-2016-3822
- https://nvd.nist.gov/vuln/detail/CVE-2017-0766
- https://access.redhat.com/security/cve/CVE-2016-3822
- https://www.cve.org/CVERecord?id=CVE-2016-3822
- https://www.anquanke.com/post/id/84323
- https://baike.baidu.com/item/jhead/7949478
- https://android.googlesource.com/platform/external/jhead/+/bae671597d47b9e5955c4cb742e468cebfd7ca6b
---

# Android libjhead 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ztXIQIuqhCwBAXBB9HY-CyyHXe8Rq1_6AiBKRJgLx091WW1GLmjaEwcM64qGW-WedK-SaPWcuOVZxvMqHPtm9df420Y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Android libjhead
- **收录日期**：2016-08-06
- **PoC 状态**：Not yet public

## 描述

Android是美国谷歌（Google）公司和开放手持设备联盟（简称OHA）共同开发的一套以Linux为基础的开源操作系统。libjhead是其中的一个用C语言开发的用来操作图像文件的EXIF信息的库。Matthias Wandel jhead是加拿大软件开发者Matthias Wandel研发的一套用于对jpeg文件头编辑修改软件。 Android libjhead中使用的Matthias Wandel jhead 2.87版本中的exif.c文件存在安全漏洞。远程攻击者可借助特制的EXIF数据利用该漏洞执行任意代码，或造成拒绝服务（越边界访问）。以下版本受到影响：Android 4.4.4之前的4.x版本，5.0.2之前的5.0.x版本，5.1.1之前的5.1.x版本，2016-08-01之前的6.x版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://source.android.com/docs/security/bulletin/2016-08-01
- https://nvd.nist.gov/vuln/detail/CVE-2016-3822
- https://nvd.nist.gov/vuln/detail/CVE-2017-0766
- https://access.redhat.com/security/cve/CVE-2016-3822
- https://www.cve.org/CVERecord?id=CVE-2016-3822
- https://www.anquanke.com/post/id/84323
- https://baike.baidu.com/item/jhead/7949478
- https://android.googlesource.com/platform/external/jhead/+/bae671597d47b9e5955c4cb742e468cebfd7ca6b
