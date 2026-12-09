---
title: 用友u8-cloud NCServiceForESBInvoker 接口反序列化漏洞
cve: ''
severity: 中危
type: Code-execution
vendor: 用友
product: 用友U8 Cloud
published: '2024-08-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gIOwmSRmGSOJNJz8b3clMoe_uoevzzwIXA1OD0JzNFZTOA482ftAUz0MGjWTw6j3fsl-4EH7KIRZmHYXktCiGe49GV1lFNFJ4VDkiL-hkat95UrvmMeqN64
references:
- https://isecurity.huawei.com/security/wiki/ips/detail?threatId=755020
---

# 用友u8-cloud NCServiceForESBInvoker 接口反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gIOwmSRmGSOJNJz8b3clMoe_uoevzzwIXA1OD0JzNFZTOA482ftAUz0MGjWTw6j3fsl-4EH7KIRZmHYXktCiGe49GV1lFNFJ4VDkiL-hkat95UrvmMeqN64) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Code-execution
- **影响产品**：用友U8 Cloud
- **收录日期**：2024-08-02
- **PoC 状态**：Not yet public

## 描述

用友u8-cloud存在反序列化漏洞。此漏洞是由于NCServiceForESBInvoker接口对用户发送的请求缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://isecurity.huawei.com/security/wiki/ips/detail?threatId=755020
