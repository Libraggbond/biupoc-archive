---
title: Android libjpeg 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: ''
product: Android libjpeg
published: '2016-11-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CEYQKkBcpyZFPtkZZeMfSFLBJM8XOYbSeV5lpYyHcrqky4n1wHh70M00E_IrnF3R7t5CLkfsMELBsevnj40Jso5bYg
references:
- https://avd.aliyun.com/detail?id=AVD-2016-6702
- https://source.android.com/docs/security/bulletin/2016-11-01?hl=zh-cn
- https://nvd.nist.gov/vuln/detail/CVE-2016-6702
- https://www.anquanke.com/post/id/219086
- https://cloud.tencent.com/developer/article/1764330
- https://research.checkpoint.com/2020/instagram_rce-code-execution-vulnerability-in-instagram-app-for-android-and-ios/
- https://www.cnvd.org.cn/flaw/show/CNVD-2016-05120
- https://support.google.com/faqs/answer/7008337?hl=zh-Hans
---

# Android libjpeg 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CEYQKkBcpyZFPtkZZeMfSFLBJM8XOYbSeV5lpYyHcrqky4n1wHh70M00E_IrnF3R7t5CLkfsMELBsevnj40Jso5bYg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Android libjpeg
- **收录日期**：2016-11-26
- **PoC 状态**：Not yet public

## 描述

Android是美国谷歌（Google）公司和开放手持设备联盟（简称OHA）共同开发的一套以Linux为基础的开源操作系统。libjpeg是其中的一个包含JPEG解码、JPEG编码和其他JPEG功能的C语言库。 Android中的libjpeg存在远程代码执行漏洞。攻击者借助特制的文件利用该漏洞以提升的权限执行任意代码。以下版本受到影响：Android 4.4.4，5.0.2，5.1.1。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2016-6702
- https://source.android.com/docs/security/bulletin/2016-11-01?hl=zh-cn
- https://nvd.nist.gov/vuln/detail/CVE-2016-6702
- https://www.anquanke.com/post/id/219086
- https://cloud.tencent.com/developer/article/1764330
- https://research.checkpoint.com/2020/instagram_rce-code-execution-vulnerability-in-instagram-app-for-android-and-ios/
- https://www.cnvd.org.cn/flaw/show/CNVD-2016-05120
- https://support.google.com/faqs/answer/7008337?hl=zh-Hans
