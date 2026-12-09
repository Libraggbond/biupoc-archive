---
title: OpenTSDB 控制台 未授权访问
cve: ''
severity: 中危
type: 认证绕过/未认证
vendor: opentsdb
product: OpenTSDB
published: '2021-12-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kdzTNKrmgoXhcOA4mrssOvzPKRnI1Q1LWJcJ5F3DEclBC4Kj1B1ZppTfvcxAcY1fasvy7BV-fuoqFf6TFA
references:
- https://www.ddpoc.com/DVB-2021-3150.html
---

# OpenTSDB 控制台 未授权访问

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kdzTNKrmgoXhcOA4mrssOvzPKRnI1Q1LWJcJ5F3DEclBC4Kj1B1ZppTfvcxAcY1fasvy7BV-fuoqFf6TFA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：OpenTSDB
- **收录日期**：2021-12-20
- **PoC 状态**：Not yet public

## 描述

Opentsdb是基于Hbase的分布式的，可伸缩的时间序列数据库。官方提供了一个web界面来提供对查询数据进行可视化分析，其背后的绘图由Gnuplot支持,OpenTSDBweb控制台未经身份验证的用户可以公开访问。导致泄露节点端信息

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-3150.html
