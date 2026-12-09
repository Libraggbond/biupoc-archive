---
title: 用友 U8 Cloud MeasureQueryFrameAction SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友U8 Cloud
published: '2024-07-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nIZBVSFYU4LE6l-8i0_lugab0xdANCSAvXoCKoxrMJYV3EmXtE8L3K-I2N91vtzoY_WNKIdiEDhCHXvfjHmuuWdrcXOQ9mZUbB4TDz6v4kM
references:
- https://cn-sec.com/archives/3005833.html
- https://xxhglzx.ayit.edu.cn/info/1019/1269.htm
- https://xxhc.shengda.edu.cn/info/1032/1168.htm
- https://www.rsrx.net/yongyou/7849.html
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MeasQueryConditionFrameAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 用友 U8 Cloud MeasureQueryFrameAction SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nIZBVSFYU4LE6l-8i0_lugab0xdANCSAvXoCKoxrMJYV3EmXtE8L3K-I2N91vtzoY_WNKIdiEDhCHXvfjHmuuWdrcXOQ9mZUbB4TDz6v4kM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友U8 Cloud
- **收录日期**：2024-07-19
- **PoC 状态**：Not yet public

## 描述

用友 U8 Cloud 在 5.0sp 前版本中 MeasureQueryFrameAction 接口存在SQL注入漏洞。攻击者可以通过构造特定的HTTP GET请求，在 TableSelectedID 参数中注入恶意SQL代码，从而在数据库中执行任意SQL查询。这种攻击可以导致数据库中的敏感信息泄露、数据篡改甚至系统控制权的获取。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/3005833.html
- https://xxhglzx.ayit.edu.cn/info/1019/1269.htm
- https://xxhc.shengda.edu.cn/info/1032/1168.htm
- https://www.rsrx.net/yongyou/7849.html
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MeasQueryConditionFrameAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
