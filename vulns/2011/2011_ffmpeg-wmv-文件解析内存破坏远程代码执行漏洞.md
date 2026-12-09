---
title: FFmpeg '.wmv'文件解析内存破坏远程代码执行漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: FFmpeg
published: '2011-05-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/o9P7O6Tkzaf8Np7HHrF6SBV6yTmTQpD3DMYN4ApY-6cc_E_vSnLlYrcJwQJYrTtZWfnrA-RVPhszr47OtAeHCtaWvhXKDT37NYMVA6_-_ak8cEchP9fv1w
references:
- https://vulners.com/seebug/SSV:20447
- https://qkl.seebug.org/vuldb/ssvid-20447
- https://www.cnblogs.com/AtesetEnginner/p/12096310.html
- https://learn.microsoft.com/zh-cn/security-updates/vulnerabilityresearchadvisories/2012/msvr12-017
- https://exchange.xforce.ibmcloud.com/vulnerabilities/79405
- http://www.linuxidc.com/Linux/2012-10/72651.htm
---

# FFmpeg '.wmv'文件解析内存破坏远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/o9P7O6Tkzaf8Np7HHrF6SBV6yTmTQpD3DMYN4ApY-6cc_E_vSnLlYrcJwQJYrTtZWfnrA-RVPhszr47OtAeHCtaWvhXKDT37NYMVA6_-_ak8cEchP9fv1w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：FFmpeg
- **收录日期**：2011-05-21
- **PoC 状态**：Not yet public

## 描述

FFmpeg是FFmpeg团队的一套可录制、转换以及流化音视频的完整解决方案。 在Mplayer和其他产品中使用的FFmpeg 0.5.4之前版本中存在内存破坏远程代码执行漏洞。远程攻击者可以借助畸形WMV文件导致拒绝服务（应用程序崩溃）或者可能执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://vulners.com/seebug/SSV:20447
- https://qkl.seebug.org/vuldb/ssvid-20447
- https://www.cnblogs.com/AtesetEnginner/p/12096310.html
- https://learn.microsoft.com/zh-cn/security-updates/vulnerabilityresearchadvisories/2012/msvr12-017
- https://exchange.xforce.ibmcloud.com/vulnerabilities/79405
- http://www.linuxidc.com/Linux/2012-10/72651.htm
