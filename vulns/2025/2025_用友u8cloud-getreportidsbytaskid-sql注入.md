---
title: 用友U8Cloud getReportIdsByTaskId sql注入
cve: ''
severity: 中危
type: SQL注入
vendor: 用友
product: 用友U8 Cloud
published: '2025-05-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/HCqjyuFPPegDGF_qVofWAV_rpU2G-zC2pDcP0H1lTgipQQAZavyBZjsKNiwlT9dU07CY1XmwlRS1_NVokMhUycBpJW6K
references:
- https://comate.baidu.com/zh/page/vj2gzmux9gm
- https://cn-sec.com/archives/4025888.html
- https://ddpoc.com/DVB-2025-9166.html
- https://mdr.skyeye.qianxin.com/forum/article/699
- https://vip.bdziyi.com/57669/
- https://www.tutusec.com/1863.html
- https://cn-sec.com/archives/tag/getreportidsbytaskid
---

# 用友U8Cloud getReportIdsByTaskId sql注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HCqjyuFPPegDGF_qVofWAV_rpU2G-zC2pDcP0H1lTgipQQAZavyBZjsKNiwlT9dU07CY1XmwlRS1_NVokMhUycBpJW6K) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：用友U8 Cloud
- **收录日期**：2025-05-16
- **PoC 状态**：Not yet public

## 描述

U8cloud系统getReportIdsByTaskId方法存在SQL注入漏洞，未经权限校验调用该方法的服务就会存在SQL注入漏洞，攻击者未经授权可以访问数据库中的数据，从而盗取用户数据，造成用户信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://comate.baidu.com/zh/page/vj2gzmux9gm
- https://cn-sec.com/archives/4025888.html
- https://ddpoc.com/DVB-2025-9166.html
- https://mdr.skyeye.qianxin.com/forum/article/699
- https://vip.bdziyi.com/57669/
- https://www.tutusec.com/1863.html
- https://cn-sec.com/archives/tag/getreportidsbytaskid
