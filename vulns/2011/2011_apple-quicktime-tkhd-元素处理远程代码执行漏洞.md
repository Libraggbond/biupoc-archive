---
title: Apple QuickTime TKHD 元素处理远程代码执行漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: apple
product: QuickTime
published: '2011-10-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7zJr2_Vv4CYSRF2ke5HrPI6JNcwOTci2gdKDTXJDpyRh84hRxpSSCICUYtF7hchINX3qIUs1aDzeREYel3TvPVHM_VNLFb7L2lXEqMgrKQPGzc3C
references:
- https://vulners.com/seebug/SSV:23145
- https://www.cnvd.org.cn/flaw/show/CNVD-2010-3085
- https://nvd.nist.gov/vuln/detail/CVE-2011-3251
- https://www.hkcert.org/tc/security-bulletin/apple-quicktime-multiple-vulnerabilities-8
- https://support.apple.com/en-gu/103338
- https://avd.aliyun.com/detail?id=AVD-2015-7092
- https://cve.scap.org.cn/vulnerabilities/vendor/apple?page=341
---

# Apple QuickTime TKHD 元素处理远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7zJr2_Vv4CYSRF2ke5HrPI6JNcwOTci2gdKDTXJDpyRh84hRxpSSCICUYtF7hchINX3qIUs1aDzeREYel3TvPVHM_VNLFb7L2lXEqMgrKQPGzc3C) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：QuickTime
- **收录日期**：2011-10-28
- **PoC 状态**：Not yet public

## 描述

Apple QuickTime是美国苹果（Apple）公司开发的一款多媒体播放软件。该软件能够处理数字视频、媒体段落等多种资源。 Apple QuickTime 7.7.1之前版本在处理特制视频文件时存在远程代码执行漏洞，攻击者可利用此漏洞以当前用户权限执行任意代码，导致应用意外终止。此漏洞不影响Mac OS X系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://vulners.com/seebug/SSV:23145
- https://www.cnvd.org.cn/flaw/show/CNVD-2010-3085
- https://nvd.nist.gov/vuln/detail/CVE-2011-3251
- https://www.hkcert.org/tc/security-bulletin/apple-quicktime-multiple-vulnerabilities-8
- https://support.apple.com/en-gu/103338
- https://avd.aliyun.com/detail?id=AVD-2015-7092
- https://cve.scap.org.cn/vulnerabilities/vendor/apple?page=341
