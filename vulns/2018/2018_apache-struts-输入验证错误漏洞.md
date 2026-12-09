---
title: Apache Struts 输入验证错误漏洞
cve: ''
severity: 高危
type: 其他
vendor: apache
product: Apache Struts
published: '2018-08-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9i8-CpA9WdZmbaswMMrcxaK8x2D28BfqS9h1LRISppbsYWc47z5CdV7Fn2S7orEv1gsiSX5yKR6abPAuJs1RaPU
references:
- https://cve.imfht.com/poc_detail/34cd951e1e3b3bd5cb0f23e771a5a9508a176ca3?lang=en
- https://cloud.tencent.com/developer/article/2626207
- https://cve.imfht.com/poc_detail/7497adab487e6ded6d88330cda9ab6a0858d1982?lang=en
- https://oopsdc.com/post/apache%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/
- https://www.cnblogs.com/mt0u/p/16138615.html
- https://xygeni.io/zh-CN/blog/understanding-cve-2023-50164-exploit/
- https://juejin.cn/post/7639592961111081010
- https://cve.imfht.com/poc_detail/103f1c0e258afce3c717540cb433e4320a6fde77?lang=en
- https://zone.huoxian.cn/d/1239-apache-struts2
- https://cve.imfht.com/detail/CVE-2017-5638
- https://www.secrss.com/articles/24780
- https://cve.imfht.com/poc_detail/6953d6c3c10840be097dae0d9848bdb0190d4477
---

# Apache Struts 输入验证错误漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9i8-CpA9WdZmbaswMMrcxaK8x2D28BfqS9h1LRISppbsYWc47z5CdV7Fn2S7orEv1gsiSX5yKR6abPAuJs1RaPU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：Apache Struts
- **收录日期**：2018-08-22
- **PoC 状态**：Not yet public

## 描述

Apache Struts是美国阿帕奇（Apache）软件基金会负责维护的一个开源项目，是一套用于创建企业级Java Web应用的开源MVC框架，主要提供两个版本框架产品，Struts 1和Struts 2。Apache Struts 2是Apache Struts的下一代产品，是在Struts 1和WebWork的技术基础上进行了合并的全新Struts 2框架，其体系结构与Struts 1差别较大。 Apache Struts 2.3版本至2.3.34版本和2.5版本至2.5.16版本中存在输入验证漏洞。远程攻击者可利用该漏洞在受影响应用程序的上下文中执行任意代码或造成拒绝服务。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/poc_detail/34cd951e1e3b3bd5cb0f23e771a5a9508a176ca3?lang=en
- https://cloud.tencent.com/developer/article/2626207
- https://cve.imfht.com/poc_detail/7497adab487e6ded6d88330cda9ab6a0858d1982?lang=en
- https://oopsdc.com/post/apache%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/
- https://www.cnblogs.com/mt0u/p/16138615.html
- https://xygeni.io/zh-CN/blog/understanding-cve-2023-50164-exploit/
- https://juejin.cn/post/7639592961111081010
- https://cve.imfht.com/poc_detail/103f1c0e258afce3c717540cb433e4320a6fde77?lang=en
- https://zone.huoxian.cn/d/1239-apache-struts2
- https://cve.imfht.com/detail/CVE-2017-5638
- https://www.secrss.com/articles/24780
- https://cve.imfht.com/poc_detail/6953d6c3c10840be097dae0d9848bdb0190d4477
