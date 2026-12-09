---
title: Telerik开发框架反序列化漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: ''
product: Telerik开发框架
published: '2024-12-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/tfook45yx_H-YObDSw7_u2krWvXR5L0TKBgo9XVBk3fFbTJmKJ53WenPt1Wv4fXep1DJtvabK9B-vYiIGueE-g
references:
- https://cloud.tencent.com/developer/article/2615818
- https://juejin.cn/post/7594266018303328319
- https://gugesay.com/archives/2849
- https://www.tenablecloud.cn/plugins/was/112521
- https://avd.aliyun.com/detail?id=AVD-2024-1800
- https://xie.infoq.cn/article/ff545b104bb2004b261996aff
- https://cn-sec.com/archives/284401.html
- https://g7shot.com/posts/net/telerik-rce/
- https://www.tenablecloud.cn/plugins/nessus/135970
- https://zhuanlan.zhihu.com/p/563773914
- https://zone.ci/aliyun/ali_highrisk/11926.html
- https://github.com/noperator/cve-2019-18935
- https://www.telerik.com/report-server/documentation/knowledge-base/deserialization-vulnerability-cve-2024-1800
- https://nvd.nist.gov/vuln/detail/CVE-2019-18935
- https://www.exploit-db.com/exploits/47793
- https://bishopfox.com/blog/cve-2019-18935-remote-code-execution-in-telerik-ui
- https://www.telerik.com/products/aspnet-ajax/documentation/knowledge-base/common-allows-javascriptserializer-deserialization
- https://github.com/sinsinology/CVE-2024-4358
---

# Telerik开发框架反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tfook45yx_H-YObDSw7_u2krWvXR5L0TKBgo9XVBk3fFbTJmKJ53WenPt1Wv4fXep1DJtvabK9B-vYiIGueE-g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：Telerik开发框架
- **收录日期**：2024-12-12
- **PoC 状态**：Not yet public

## 描述

反序列化漏洞主要发生在应用程序未对用户输入的序列化字符串进行充分检查的情况下，攻击者可以通过构造恶意的序列化数据来进行攻击，从而控制应用程序的行为，执行任意代码，访问或修改敏感数据，甚至可能导致整个系统的控制权被攻陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cloud.tencent.com/developer/article/2615818
- https://juejin.cn/post/7594266018303328319
- https://gugesay.com/archives/2849
- https://www.tenablecloud.cn/plugins/was/112521
- https://avd.aliyun.com/detail?id=AVD-2024-1800
- https://xie.infoq.cn/article/ff545b104bb2004b261996aff
- https://cn-sec.com/archives/284401.html
- https://g7shot.com/posts/net/telerik-rce/
- https://www.tenablecloud.cn/plugins/nessus/135970
- https://zhuanlan.zhihu.com/p/563773914
- https://zone.ci/aliyun/ali_highrisk/11926.html
- https://github.com/noperator/cve-2019-18935
- https://www.telerik.com/report-server/documentation/knowledge-base/deserialization-vulnerability-cve-2024-1800
- https://nvd.nist.gov/vuln/detail/CVE-2019-18935
- https://www.exploit-db.com/exploits/47793
- https://bishopfox.com/blog/cve-2019-18935-remote-code-execution-in-telerik-ui
- https://www.telerik.com/products/aspnet-ajax/documentation/knowledge-base/common-allows-javascriptserializer-deserialization
- https://github.com/sinsinology/CVE-2024-4358
