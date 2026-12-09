---
title: 用友u8-cloud LoggingConfigServlet和ClientRequestDispatch 存在反序列化漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: 用友
product: 用友U8 Cloud
published: '2024-07-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/eGBWMvLdK84xOuD0nNLIOrCyfDnxtv0_a-D7zY9h_223YRo8vV3KPJiLzcwfGiw1jVRZ2z3-8nAWFF_vnuXbUuvg8DWhc4UdH4I9ovi0VIvmZ_XM5IGYj2v5zgQn27496jMOf3y6oPFwfZrl_Q
references:
- https://www.ddpoc.com/DVB-2024-7644.html
---

# 用友u8-cloud LoggingConfigServlet和ClientRequestDispatch 存在反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eGBWMvLdK84xOuD0nNLIOrCyfDnxtv0_a-D7zY9h_223YRo8vV3KPJiLzcwfGiw1jVRZ2z3-8nAWFF_vnuXbUuvg8DWhc4UdH4I9ovi0VIvmZ_XM5IGYj2v5zgQn27496jMOf3y6oPFwfZrl_Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：用友U8 Cloud
- **收录日期**：2024-07-26
- **PoC 状态**：Not yet public

## 描述

U8cloud是用友针对企业级市场推出的云ERP整体解决方案，它全面支持集团管理、异地经营，集采集销多组织业务协同、多工厂制造、人力资源集团管理与服务、客户O2O商业创新。用友U8cloud存在反序列化漏洞，攻击者可以通过该漏洞执行任意命令获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-7644.html
