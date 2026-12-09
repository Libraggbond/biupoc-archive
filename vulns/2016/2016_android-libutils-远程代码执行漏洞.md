---
title: Android LibUtils 远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: Android LibUtils
published: '2016-09-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Qp3B0MxYztmfSD40SM1pVdMyZKVbfWRSIN6oi8X3HlkBKXLsh0nKJttM9YX8LmXpgHMGidqC7LnqE_QKEzuXJox9ZUc
references:
- https://cve.imfht.com/poc_detail/efb3387f05739712282502a63e4b48ba0a371ab7
- https://source.android.com/docs/security/bulletin/2016-09-01?hl=zh-cn
- https://nvd.nist.gov/vuln/detail/CVE-2017-0841
- https://projectzero.google/2016/09/return-to-libstagefright-exploiting.html
- https://source.android.com/docs/security/bulletin/2015-11-01?hl=zh-cn
- https://nvd.nist.gov/vuln/detail/CVE-2016-3861
- https://vulnerability.circl.lu/vuln/cve-2015-6609
- https://android.googlesource.com/platform/system/core/+/master/libutils/Unicode.cpp
- https://threatpost.com/patched-android-libutils-vulnerability-harkens-back-to-stagefright/120481/
- https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2017-0841
---

# Android LibUtils 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Qp3B0MxYztmfSD40SM1pVdMyZKVbfWRSIN6oi8X3HlkBKXLsh0nKJttM9YX8LmXpgHMGidqC7LnqE_QKEzuXJox9ZUc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Android LibUtils
- **收录日期**：2016-09-12
- **PoC 状态**：Not yet public

## 描述

Android是美国谷歌（Google）公司和开放手持设备联盟（简称OHA）共同开发的一套以Linux为基础的开源操作系统。Libutils是Android的一个底层库。 Android LibUtils中存在远程代码执行漏洞，该漏洞源于程序没有正确处理Unicode字符编码与不同编码宽度的转换。远程攻击者可通过特制的文件利用该漏洞执行任意代码，或造成拒绝服务（基于堆的缓冲区溢出）。以下版本受到影响：Android 4.4.4之前的4.x版本，5.0.2之前的5.0.x版本，5.1.1之前的5.1.x版本，2016-09-01之前的6.x版本，2016-09-01之前的7.0版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/poc_detail/efb3387f05739712282502a63e4b48ba0a371ab7
- https://source.android.com/docs/security/bulletin/2016-09-01?hl=zh-cn
- https://nvd.nist.gov/vuln/detail/CVE-2017-0841
- https://projectzero.google/2016/09/return-to-libstagefright-exploiting.html
- https://source.android.com/docs/security/bulletin/2015-11-01?hl=zh-cn
- https://nvd.nist.gov/vuln/detail/CVE-2016-3861
- https://vulnerability.circl.lu/vuln/cve-2015-6609
- https://android.googlesource.com/platform/system/core/+/master/libutils/Unicode.cpp
- https://threatpost.com/patched-android-libutils-vulnerability-harkens-back-to-stagefright/120481/
- https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2017-0841
