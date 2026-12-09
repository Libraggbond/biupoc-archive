---
title: 多款Adobe产品远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: adobe
product: Adobe
published: '2015-12-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/HP9_HU8lJo9Ydn7Oa2gZ__4wa2OC3NEh3nviIGkJFR3Y5znY-BtfZF-D2J0-U1Jo1xWsFXHnCaCsBzmBBR89YTQg1UA
references:
- https://zone.ci/aliyun/ali_nvd/187420.html
- https://nic.seu.edu.cn/info/1047/1338.htm
- https://www.h3c.com/cn/d_201807/1089739_30003_0.htm
- https://blog.csdn.net/blackorbird/article/details/160063829
- https://cloud.tencent.com/developer/article/2657142
- https://blog.nsfocus.net/tag/adobe%E6%BC%8F%E6%B4%9E/
- https://xjzx.ccit.edu.cn/info/1013/1660.htm
- https://www.h3c.com/cn/d_201708/1022071_30003_0.htm
- https://cloud.tencent.com/developer/article/2549680
- https://www.venustech.com.cn/new_type/aqtg/20260413/29300.html
- https://helpx.adobe.com/security/products/acrobat/apsb26-43.html
- https://www.cisecurity.org/advisory/multiple-vulnerabilities-in-adobe-products-could-allow-for-arbitrary-code-execution_2026-046
- https://www.securityweek.com/adobe-patches-55-vulnerabilities-across-11-products/
- https://www.hkcert.org/security-bulletin/adobe-products-remote-code-execution-vulnerability_20220214
- https://thehackernews.com/2026/04/adobe-patches-actively-exploited.html
---

# 多款Adobe产品远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HP9_HU8lJo9Ydn7Oa2gZ__4wa2OC3NEh3nviIGkJFR3Y5znY-BtfZF-D2J0-U1Jo1xWsFXHnCaCsBzmBBR89YTQg1UA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Adobe
- **收录日期**：2015-12-10
- **PoC 状态**：Not yet public

## 描述

Adobe Flash Player、Adobe AIR SDK和Adobe AIR SDK & Compiler都是美国奥多比（Adobe）公司的产品。Adobe Flash Player是一款多媒体播放器产品；Adobe AIR SDK和Adobe AIR SDK & Compiler都是适用于Adobe AIR（一个跨操作系统的运行时环境）的标准开发工具包。 多款Adobe产品的SharedObject对象实现过程中存在安全漏洞。攻击者可借助getRemote调用期间的类型混淆利用该漏洞执行任意代码，控制受影响系统。以下产品及版本受到影响：基于Windows和Macintosh平台的Adobe Flash Player Desktop Runtime 19.0.0.245及之前版本和Adobe Flash Player Extended Support Release 18.0.0.261及之前版本，基于Windows、Macintosh、Linux和ChromeOS平台的Adobe Flash Player for Google Chrome 19.0.0.245及之前版本，基于Windows 10平台的Adobe Flash Player for Microsoft Edge and Internet Explorer 11 19.0.0.245及之前版本，基于Windows 8.0和8.1平台的Adobe Flash Player for Internet Explorer 10 and 11 19.0.0.245及之前版本，基于Linux平台的Adobe Flash Player for Linux 11.2.202.548及之前版本，基于Windows和Macintosh平台的AIR Desktop Runtime 19.0.0.241及之前版本，基于Windows、Macintosh、Android和iOS平台的AIR SDK 19.0.0.241及之前版本和AIR SDK & Compiler 19.0.0.241及之前版本，基于Android平台的AIR for Android 19.0.0.241及之前版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zone.ci/aliyun/ali_nvd/187420.html
- https://nic.seu.edu.cn/info/1047/1338.htm
- https://www.h3c.com/cn/d_201807/1089739_30003_0.htm
- https://blog.csdn.net/blackorbird/article/details/160063829
- https://cloud.tencent.com/developer/article/2657142
- https://blog.nsfocus.net/tag/adobe%E6%BC%8F%E6%B4%9E/
- https://xjzx.ccit.edu.cn/info/1013/1660.htm
- https://www.h3c.com/cn/d_201708/1022071_30003_0.htm
- https://cloud.tencent.com/developer/article/2549680
- https://www.venustech.com.cn/new_type/aqtg/20260413/29300.html
- https://helpx.adobe.com/security/products/acrobat/apsb26-43.html
- https://www.cisecurity.org/advisory/multiple-vulnerabilities-in-adobe-products-could-allow-for-arbitrary-code-execution_2026-046
- https://www.securityweek.com/adobe-patches-55-vulnerabilities-across-11-products/
- https://www.hkcert.org/security-bulletin/adobe-products-remote-code-execution-vulnerability_20220214
- https://thehackernews.com/2026/04/adobe-patches-actively-exploited.html
