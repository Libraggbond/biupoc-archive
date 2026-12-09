---
title: JeecgBoot httptrace 接口认证信息泄露
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: jeecg
product: Jeecg
published: '2023-02-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qis8u87FBhdacdh_y0aTuzqB9wUKtBJ-VHHJYB6uvMbFhDF1p76dzvAu3X_-7h2Z09SN7d3tfB-DnIQuoQhCDRDCOzLVx38
references:
- https://github.com/jeecgboot/jeecg-boot/issues/2793
- https://www.moonsec.com/9096.html
- https://blog.csdn.net/m0_71784624/article/details/142208803
- https://zone.huoxian.cn/d/2990
- https://cn-sec.com/archives/3351345.html
- https://www.ddpoc.com/DVB-2023-4325.html
- https://github.com/MInggongK/jeecg-
- https://www.cnblogs.com/tlnshuju/p/19314624
- https://cloud.tencent.com/developer/article/2473784
- https://zhuanlan.zhihu.com/p/1888282077968958078
---

# JeecgBoot httptrace 接口认证信息泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qis8u87FBhdacdh_y0aTuzqB9wUKtBJ-VHHJYB6uvMbFhDF1p76dzvAu3X_-7h2Z09SN7d3tfB-DnIQuoQhCDRDCOzLVx38) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：Jeecg
- **收录日期**：2023-02-12
- **PoC 状态**：Not yet public

## 描述

JeecgBoot 是JeecgBoot社区的一款基于代码生成器的低代码平台。在JeecgBoot 2.4.5 版本中，攻击者可以通过 httptrace 接口获取到敏感信息，其中可能包含应用系统认证凭据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/jeecgboot/jeecg-boot/issues/2793
- https://www.moonsec.com/9096.html
- https://blog.csdn.net/m0_71784624/article/details/142208803
- https://zone.huoxian.cn/d/2990
- https://cn-sec.com/archives/3351345.html
- https://www.ddpoc.com/DVB-2023-4325.html
- https://github.com/MInggongK/jeecg-
- https://www.cnblogs.com/tlnshuju/p/19314624
- https://cloud.tencent.com/developer/article/2473784
- https://zhuanlan.zhihu.com/p/1888282077968958078
