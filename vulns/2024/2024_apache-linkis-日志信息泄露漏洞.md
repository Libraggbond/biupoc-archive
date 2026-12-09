---
title: Apache Linkis 日志信息泄露漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: apache
product: Apache Linkis
published: '2024-03-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ux_Nkm9OvK4Y0MpDvr1Fby71ctXVu0rVK32uaL5qVp7fFoKmRPr2piyhk4bQmjdwlfzPvs6KhnyAVTvcvdqJQAU
references: []
---

# Apache Linkis 日志信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ux_Nkm9OvK4Y0MpDvr1Fby71ctXVu0rVK32uaL5qVp7fFoKmRPr2piyhk4bQmjdwlfzPvs6KhnyAVTvcvdqJQAU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：Apache Linkis
- **收录日期**：2024-03-19
- **PoC 状态**：Not yet public

## 描述

Apache Linkis是美国阿帕奇（Apache）基金会的一款中间件产品，可以在上层应用和底层数据引擎之间建立起有效的连接。 Apache Linkis 1.4.0 版本及之前版本存在日志信息泄露漏洞，该漏洞源于使用Linkis数据源模块的Oracle数据源时，密码会打印到日志中。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
