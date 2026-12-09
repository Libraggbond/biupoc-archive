---
title: 汉王e脸通综合管理平台 addVisitDeviceAppointmentInfoTest 反序列化漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: 汉王
product: 汉王e脸通综合管理平台
published: '2025-07-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TOWU4fIJM8ocebvUulrURUNxCk1W3lfKyoeTfsH0Bj0SLWUw72LuTXeLkqhLS3JE2Lr-fO1wRhZ6X2lPUqyP3cCqpHiBfPbDsIsEapE2IDKv2-ehU2B3ftxRUtXi19YQGa9Lk3N6DTD0zgonkO1y
references:
- https://mrxn.net/jswz/hanvon-efacego-addVisitDeviceAppointmentInfoTest-fastjson-rce.html
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://mrxn.net/tag/rce/page/4
---

# 汉王e脸通综合管理平台 addVisitDeviceAppointmentInfoTest 反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TOWU4fIJM8ocebvUulrURUNxCk1W3lfKyoeTfsH0Bj0SLWUw72LuTXeLkqhLS3JE2Lr-fO1wRhZ6X2lPUqyP3cCqpHiBfPbDsIsEapE2IDKv2-ehU2B3ftxRUtXi19YQGa9Lk3N6DTD0zgonkO1y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：汉王e脸通综合管理平台
- **收录日期**：2025-07-08
- **PoC 状态**：Not yet public

## 描述

汉王e脸通综合管理平台addVisitDeviceAppointmentInfoTest.do 接口存在 fastjson反序列化远程命令执行漏洞。攻击者通过向该接口提交特制的 JSON 数据，利用 fastjson 反序列化缺陷，实现任意命令执行

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/hanvon-efacego-addVisitDeviceAppointmentInfoTest-fastjson-rce.html
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://mrxn.net/tag/rce/page/4
