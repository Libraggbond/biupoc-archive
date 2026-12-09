---
title: 美特CRM存在druid未授权访问漏洞
cve: ''
severity: 中危
type: 认证绕过/未认证
vendor: 美特
product: 美特CRM
published: '2025-07-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/r94hDXXOnxoQENyk5vEJJABLVsForPbbzV-8voF7u6z63y75g4juMoK1K3QROthCQv1F4M535uAVeEvPZB8VZ3jzpbk
references:
- https://www.ddpoc.com/DVB-2025-9531.html
- https://www.wlaqsys.com/archives/12256
- https://cn-sec.com/archives/4230118.html
- https://github.com/kk12-30/2025hvv
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.wlaqsys.com/page/3
- https://security.zone.ci/e/tags/?tagname=druid
---

# 美特CRM存在druid未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/r94hDXXOnxoQENyk5vEJJABLVsForPbbzV-8voF7u6z63y75g4juMoK1K3QROthCQv1F4M535uAVeEvPZB8VZ3jzpbk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：美特CRM
- **收录日期**：2025-07-03
- **PoC 状态**：Not yet public

## 描述

美特CRM系统Druid未授权访问漏洞是指当阿里云的Druid数据库连接池监控页面未配置访问权限控制时，攻击者可直接访问该页面，获取敏感信息（如SQL查询、数据源配置、请求统计等），可能导致数据库结构泄露、SQL注入攻击或系统性能数据暴露，威胁应用安全。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-9531.html
- https://www.wlaqsys.com/archives/12256
- https://cn-sec.com/archives/4230118.html
- https://github.com/kk12-30/2025hvv
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.wlaqsys.com/page/3
- https://security.zone.ci/e/tags/?tagname=druid
