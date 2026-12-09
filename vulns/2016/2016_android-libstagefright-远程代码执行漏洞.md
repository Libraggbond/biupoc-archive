---
title: Android libstagefright 远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: Android libstagefright
published: '2016-04-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/crrCCgPF4HX7Sm83u9ZLa3hoCZqBmiMg-cvvrPIM8A5uzwpHbjdYMn_psgqjnEpLYfjU2CjAswj0v4nBTEB9YAfS5zQ1rjvr1Hc
references:
- https://zh.wikipedia.org/wiki/Stagefright%E6%BC%8F%E6%B4%9E
- https://en.wikipedia.org/wiki/Stagefright_(bug)
- https://www.hkcert.org/tc/security-bulletin/android-stagefright-20-media-library-remote-code-execution-vulnerabilities
- https://www.exploit-db.com/exploits/38124
- https://nvd.nist.gov/vuln/detail/CVE-2015-1538
- https://source.android.com/docs/security/bulletin/2015-10-01?hl=zh-cn
- https://zimperium.com/blog/the-latest-on-stagefright-cve-2015-1538-exploit-is-now-available-for-testing-purposes
- https://www.kb.cert.org/vuls/id/924951
- https://tttang.com/archive/591/
- https://developer.aliyun.com/article/116235
---

# Android libstagefright 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/crrCCgPF4HX7Sm83u9ZLa3hoCZqBmiMg-cvvrPIM8A5uzwpHbjdYMn_psgqjnEpLYfjU2CjAswj0v4nBTEB9YAfS5zQ1rjvr1Hc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Android libstagefright
- **收录日期**：2016-04-18
- **PoC 状态**：Not yet public

## 描述

Android是美国谷歌（Google）公司和开放手持设备联盟（简称OHA）共同开发的一套以Linux为基础的开源操作系统。libstagefright是其中的一个硬解码支持库。 Android 6.0之前版本和6.0.1之前版本的libstagefright中的H.264解码器存在远程代码执行漏洞。远程攻击者可借助特制的媒体文件利用该漏洞造成拒绝服务（内存损坏）或执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zh.wikipedia.org/wiki/Stagefright%E6%BC%8F%E6%B4%9E
- https://en.wikipedia.org/wiki/Stagefright_(bug)
- https://www.hkcert.org/tc/security-bulletin/android-stagefright-20-media-library-remote-code-execution-vulnerabilities
- https://www.exploit-db.com/exploits/38124
- https://nvd.nist.gov/vuln/detail/CVE-2015-1538
- https://source.android.com/docs/security/bulletin/2015-10-01?hl=zh-cn
- https://zimperium.com/blog/the-latest-on-stagefright-cve-2015-1538-exploit-is-now-available-for-testing-purposes
- https://www.kb.cert.org/vuls/id/924951
- https://tttang.com/archive/591/
- https://developer.aliyun.com/article/116235
