---
title: Android Skia 远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: Android Skia
published: '2016-11-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_49PuB2ILinFGdhxk360fuVOzBDHXN2RWW5wRIUTITS-IysRTWqSQWyhVeBFYnc_MHidBm1VyWRHXHw248bVJw
references:
- https://androidvulnerabilities.org/by/category/Remote%20Code%20Execution%20Vulnerability%20in%20Skia
- https://www.4hou.com/posts/NpLK
- https://www.secrss.com/articles/19285
- https://dawuge.github.io/2020/09/26/2020-9-26-samsung%E6%BC%8F%E6%B4%9E%E6%8C%96%E6%8E%98-skia-codec%E8%A7%A3%E6%9E%90%E5%99%A8%E5%BC%95%E6%93%8E/
- https://project-zero.issues.chromium.org/42451103
- https://nvd.nist.gov/vuln/detail/CVE-2026-3909
- https://cvefeed.io/vuln/detail/CVE-2026-3909
- https://www.cvedetails.com/cve/CVE-2015-6617/
- https://www.kb.cert.org/vuls/id/366027
- https://zeropath.com/blog/android-skia-cve-2025-32318-summary
- https://source.android.com/docs/security/bulletin/2015-12-01
- https://projectzero.google/2020/08/mms-exploit-part-5-defeating-aslr-getting-rce.html
---

# Android Skia 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_49PuB2ILinFGdhxk360fuVOzBDHXN2RWW5wRIUTITS-IysRTWqSQWyhVeBFYnc_MHidBm1VyWRHXHw248bVJw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Android Skia
- **收录日期**：2016-11-26
- **PoC 状态**：Not yet public

## 描述

Google Skia是美国谷歌（Google）公司的一个开源且基于C++的图形库，它可应用于Mozilla Firefox、Google Chrome等浏览器中，也可用在Android开放手机平台中。 Android 7.0版本中的Skia存在远程代码执行漏洞。攻击者可借助特制的文件利用该漏洞在Gallery进程上下文中执行任意代码，也可能造成拒绝服务（内存损坏）。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://androidvulnerabilities.org/by/category/Remote%20Code%20Execution%20Vulnerability%20in%20Skia
- https://www.4hou.com/posts/NpLK
- https://www.secrss.com/articles/19285
- https://dawuge.github.io/2020/09/26/2020-9-26-samsung%E6%BC%8F%E6%B4%9E%E6%8C%96%E6%8E%98-skia-codec%E8%A7%A3%E6%9E%90%E5%99%A8%E5%BC%95%E6%93%8E/
- https://project-zero.issues.chromium.org/42451103
- https://nvd.nist.gov/vuln/detail/CVE-2026-3909
- https://cvefeed.io/vuln/detail/CVE-2026-3909
- https://www.cvedetails.com/cve/CVE-2015-6617/
- https://www.kb.cert.org/vuls/id/366027
- https://zeropath.com/blog/android-skia-cve-2025-32318-summary
- https://source.android.com/docs/security/bulletin/2015-12-01
- https://projectzero.google/2020/08/mms-exploit-part-5-defeating-aslr-getting-rce.html
