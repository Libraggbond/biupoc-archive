---
title: FFmpeg VC-1文件解析内存破坏远程代码执行漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: ''
product: FFmpeg
published: '2011-05-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/JVdq1j99JymkeJowF28PDAwaJEnoj7AxXBFJr2jWye7B9Xx2pAAzVi-Gbt7Buedv2VUscdXoOuMNFvtmuN98Y27NfG45s1_-banaTonjMgJ-TpPjQ0o
references:
- https://www.nsfocus.net/vulndb/16872
- https://vulners.com/seebug/SSV:20448
- https://nvd.nist.gov/vuln/detail/CVE-2011-0723
- https://nvd.nist.gov/vuln/detail/CVE-2011-2160
- https://ubuntu.com/security/CVE-2011-0723
- https://github.com/advisories/ghsa-xcpc-jvcx-3fxc
- https://security.snyk.io/vuln/SNYK-DEBIAN14-FFMPEG-11741730
- https://www.cnblogs.com/AtesetEnginner/p/12096310.html
---

# FFmpeg VC-1文件解析内存破坏远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JVdq1j99JymkeJowF28PDAwaJEnoj7AxXBFJr2jWye7B9Xx2pAAzVi-Gbt7Buedv2VUscdXoOuMNFvtmuN98Y27NfG45s1_-banaTonjMgJ-TpPjQ0o) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：FFmpeg
- **收录日期**：2011-05-21
- **PoC 状态**：Not yet public

## 描述

FFmpeg是FFmpeg团队的一套可录制、转换以及流化音视频的完整解决方案。 在Mplayer和其他产品中使用的FFmpeg 0.5.x版本中存在内存破坏远程代码执行漏洞。远程攻击者可以借助畸形的VC-1文件导致拒绝服务（应用程序崩溃）或者可能执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.nsfocus.net/vulndb/16872
- https://vulners.com/seebug/SSV:20448
- https://nvd.nist.gov/vuln/detail/CVE-2011-0723
- https://nvd.nist.gov/vuln/detail/CVE-2011-2160
- https://ubuntu.com/security/CVE-2011-0723
- https://github.com/advisories/ghsa-xcpc-jvcx-3fxc
- https://security.snyk.io/vuln/SNYK-DEBIAN14-FFMPEG-11741730
- https://www.cnblogs.com/AtesetEnginner/p/12096310.html
