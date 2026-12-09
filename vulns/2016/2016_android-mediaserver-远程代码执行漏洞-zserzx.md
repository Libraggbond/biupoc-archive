---
title: Android Mediaserver 远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: Android Mediaserver
published: '2016-12-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zserZxGx6dvkKrKGXjjf9rfeP-TZnySSrsUnOTSqztQjZl1z7p25-ym2yULBMEk1XYJ5yxQzKDfnVEIcR2EP_Bi45jBXH0k
references:
- https://www1.szu.edu.cn/nc/view.asp?id=399
- https://avd.aliyun.com/detail?id=AVD-2017-0407
- https://cve.circl.lu/vuln/cnvd-2017-07090
- https://m.linuxidc.com/Linux/2016-01/127195.htm
- https://zone.ci/aliyun/ali_nvd/148815.html
- https://source.android.com/docs/security/bulletin/2015-10-01?hl=zh-cn
- https://www.h3c.com/cn/d_201803/1068806_30003_0.htm
- https://cve.imfht.com/detail/CVE-2016-2428
- https://www.cnvd.org.cn/patchInfo/show/83872
- https://www1.szu.edu.cn/nc/view.asp?id=334
- https://www.fortinet.com/blog/threat-research/deep-analysis-of-cve-2016-3820-remote-code-execution-vulnerability-in-android-mediaserver
- https://source.android.com/docs/security/bulletin/2015-10-01
- https://avd.aliyun.com/detail?id=AVD-2016-3821
---

# Android Mediaserver 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zserZxGx6dvkKrKGXjjf9rfeP-TZnySSrsUnOTSqztQjZl1z7p25-ym2yULBMEk1XYJ5yxQzKDfnVEIcR2EP_Bi45jBXH0k) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Android Mediaserver
- **收录日期**：2016-12-14
- **PoC 状态**：Not yet public

## 描述

Android是美国谷歌（Google）公司和开放手持设备联盟（简称OHA）共同开发的一套以Linux为基础的开源操作系统。Mediaserver是其中的一个多媒体服务组件。 Android 7.0版本中的Mediaserver存在远程代码执行漏洞。攻击者可利用该漏洞在Mediaserver进程上下文中执行任意代码，也可能造成拒绝服务（内存损坏）。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www1.szu.edu.cn/nc/view.asp?id=399
- https://avd.aliyun.com/detail?id=AVD-2017-0407
- https://cve.circl.lu/vuln/cnvd-2017-07090
- https://m.linuxidc.com/Linux/2016-01/127195.htm
- https://zone.ci/aliyun/ali_nvd/148815.html
- https://source.android.com/docs/security/bulletin/2015-10-01?hl=zh-cn
- https://www.h3c.com/cn/d_201803/1068806_30003_0.htm
- https://cve.imfht.com/detail/CVE-2016-2428
- https://www.cnvd.org.cn/patchInfo/show/83872
- https://www1.szu.edu.cn/nc/view.asp?id=334
- https://www.fortinet.com/blog/threat-research/deep-analysis-of-cve-2016-3820-remote-code-execution-vulnerability-in-android-mediaserver
- https://source.android.com/docs/security/bulletin/2015-10-01
- https://avd.aliyun.com/detail?id=AVD-2016-3821
