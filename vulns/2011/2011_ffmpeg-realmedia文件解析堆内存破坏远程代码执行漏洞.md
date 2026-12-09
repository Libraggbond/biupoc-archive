---
title: FFmpeg RealMedia文件解析堆内存破坏远程代码执行漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: FFmpeg RealMedia
published: '2011-05-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PON6ty4OEPH0Crdi07lpiMbWHObA76zbPzKJ4ezF-uPQ0B1S48ZIusTj5XlgBELoLcVyppBb1Mk8sPliv7CDCEOX0yr-c42uSkCpJYWt7BfZenIgSopohZJKP6rfFA
references:
- https://cve.imfht.com/detail/CVE-2011-0722
- https://qkl.seebug.org/vuldb/ssvid-20443
- https://nvd.nist.gov/vuln/detail/CVE-2011-0722
- https://ffmpeg.org/security.html
- https://cve.imfht.com/detail/CVE-2011-0722?lang=en
- https://ftp.bme.hu/pub/mirrors/tmp3/deb.freexian.com/dists/deb.freexian.com/extended-lts/tracker/CVE-2011-0722.html
---

# FFmpeg RealMedia文件解析堆内存破坏远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PON6ty4OEPH0Crdi07lpiMbWHObA76zbPzKJ4ezF-uPQ0B1S48ZIusTj5XlgBELoLcVyppBb1Mk8sPliv7CDCEOX0yr-c42uSkCpJYWt7BfZenIgSopohZJKP6rfFA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：FFmpeg RealMedia
- **收录日期**：2011-05-21
- **PoC 状态**：Not yet public

## 描述

FFmpeg是FFmpeg团队的一套可录制、转换以及流化音视频的完整解决方案。 在Mplayer和其他产品中使用的FFmpeg 0.5.4之前版本中存在堆内存破坏远程代码执行漏洞。远程攻击者可以借助畸形的RealMedia文件导致拒绝服务（应用程序崩溃）或者可能执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2011-0722
- https://qkl.seebug.org/vuldb/ssvid-20443
- https://nvd.nist.gov/vuln/detail/CVE-2011-0722
- https://ffmpeg.org/security.html
- https://cve.imfht.com/detail/CVE-2011-0722?lang=en
- https://ftp.bme.hu/pub/mirrors/tmp3/deb.freexian.com/dists/deb.freexian.com/extended-lts/tracker/CVE-2011-0722.html
