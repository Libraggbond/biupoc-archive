---
title: 用友NC 电采warningDetailInfo SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友NC
published: '2024-06-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nW7laVS9xkexJhHLsyx2woYfgP8m9uw2AGywE3a9NQweBGxaaAPw2e6-aTaAB0zkFq8mhIOyh7_0prg2nWsAcYbKZcSH1wlKzfpJ
references:
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-warningDetailInfo%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2772494.html
- https://www.ddpoc.com/DVB-2024-8583.html
- https://github.com/zan8in/wy876-POC
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-07567
- https://github.com/admin772/POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-warningDetailInfo%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/1932214870562047555
---

# 用友NC 电采warningDetailInfo SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nW7laVS9xkexJhHLsyx2woYfgP8m9uw2AGywE3a9NQweBGxaaAPw2e6-aTaAB0zkFq8mhIOyh7_0prg2nWsAcYbKZcSH1wlKzfpJ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友NC
- **收录日期**：2024-06-20
- **PoC 状态**：Not yet public

## 描述

NC系统可以利用/ebvp/infopub/warningDetailInfo接口的 pkMessage参数，实现sql注入，从而窃取服务器信息。影响版本:NC63、NC633、NC65

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-warningDetailInfo%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2772494.html
- https://www.ddpoc.com/DVB-2024-8583.html
- https://github.com/zan8in/wy876-POC
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-07567
- https://github.com/admin772/POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-warningDetailInfo%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/1932214870562047555
