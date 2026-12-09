---
title: Android mediaserver 远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: Android mediaserver
published: '2016-04-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6Oa8Yor9QbVWDazDOvFkR0wwzHIoWAYPgMWIH7G-Vy7Pxubx3unU3hwvqEKZFQcTT72aKFR23qBJUiT2Wx0kiIEIORyInFY
references:
- https://www1.szu.edu.cn/nc/view.asp?id=399
- https://avd.aliyun.com/detail?id=AVD-2017-0407
- https://cve.circl.lu/vuln/cnvd-2017-07090
- https://zone.ci/aliyun/ali_nvd/186977.html
- https://m.linuxidc.com/Linux/2016-01/127195.htm
- https://source.android.com/docs/security/bulletin/2015-10-01?hl=zh-cn
- https://www.fortinet.com/blog/threat-research/deep-analysis-of-cve-2016-3820-remote-code-execution-vulnerability-in-android-mediaserver
- https://cve.imfht.com/detail/CVE-2016-2428
- https://avd.aliyun.com/detail?id=AVD-2016-3821
- https://nvd.nist.gov/vuln/detail/cve-2017-0467
- https://www.cvedetails.com/cve/CVE-2017-0406/
- https://github.com/advisories/ghsa-cj3v-2vhf-wvcp
---

# Android mediaserver 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6Oa8Yor9QbVWDazDOvFkR0wwzHIoWAYPgMWIH7G-Vy7Pxubx3unU3hwvqEKZFQcTT72aKFR23qBJUiT2Wx0kiIEIORyInFY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Android mediaserver
- **收录日期**：2016-04-18
- **PoC 状态**：Not yet public

## 描述

Android是美国谷歌（Google）公司和开放手持设备联盟（简称OHA）共同开发的一套以Linux为基础的开源操作系统。 Android 6.0之前版本和6.0.1之前版本的mediaserver中的Media Codec中的媒体编解码器存在远程代码执行漏洞。远程攻击者可借助特制的媒体文件利用该漏洞造成拒绝服务（内存损坏）或执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www1.szu.edu.cn/nc/view.asp?id=399
- https://avd.aliyun.com/detail?id=AVD-2017-0407
- https://cve.circl.lu/vuln/cnvd-2017-07090
- https://zone.ci/aliyun/ali_nvd/186977.html
- https://m.linuxidc.com/Linux/2016-01/127195.htm
- https://source.android.com/docs/security/bulletin/2015-10-01?hl=zh-cn
- https://www.fortinet.com/blog/threat-research/deep-analysis-of-cve-2016-3820-remote-code-execution-vulnerability-in-android-mediaserver
- https://cve.imfht.com/detail/CVE-2016-2428
- https://avd.aliyun.com/detail?id=AVD-2016-3821
- https://nvd.nist.gov/vuln/detail/cve-2017-0467
- https://www.cvedetails.com/cve/CVE-2017-0406/
- https://github.com/advisories/ghsa-cj3v-2vhf-wvcp
