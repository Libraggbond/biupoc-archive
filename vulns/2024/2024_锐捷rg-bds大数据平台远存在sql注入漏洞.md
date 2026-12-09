---
title: 锐捷RG-BDS大数据平台远存在sql注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 锐捷
product: 锐捷RG-BDS大数据平台
published: '2024-08-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WeQINEna9xMPvHgthjUhD0M-5mCe9Xrr-CsGlkKA7mJT4u7pTy5VUxTri2nq1-WrvB9zQd603aqhEx6CcnTozVlljKIrkJ1gglciVx75
references: []
---

# 锐捷RG-BDS大数据平台远存在sql注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WeQINEna9xMPvHgthjUhD0M-5mCe9Xrr-CsGlkKA7mJT4u7pTy5VUxTri2nq1-WrvB9zQd603aqhEx6CcnTozVlljKIrkJ1gglciVx75) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：锐捷RG-BDS大数据平台
- **收录日期**：2024-08-01
- **PoC 状态**：Not yet public

## 描述

RG-BDS大数据安全平台是协助用户实现安全策略管理、安全组织管理、安全运作管理和安全技术框架的中心枢纽，产品架构采用包括数据存储、管理控制、处理分析、采集控制四大组件的综合日志分析平台。由于该软件的Web应用对用户的输入未进行有效过滤，导致可以进行sql注入，可以注出管理员账号密码进行后台登录。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
