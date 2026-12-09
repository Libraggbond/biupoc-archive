---
title: 用友 U8 Cloud /servlet/~iufo/nc.itf.iufo.mobilereport.data.ReportDetailDataQuery SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,两高一弱
vendor: 用友
product: 用友U8 Cloud
published: '2024-08-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fwgHkL_vn6dAO0wjPr3QGVXefBNX7SKQzyFF5weXf04xd_P8WlLton3OcD3dlbH2WCpJ-YQm7mEjHKArwp-gPCHvICVzuWu602d4J8CtW7gKApToeXb1m_IP4arVe1EG6tKmrgWQqGvpLB5PnuFevqL7ruYAXA
references:
- https://github.com/luck-ying/Library-POC/blob/master/%E7%94%A8%E5%8F%8B/%E7%94%A8%E5%8F%8BU8C-ReportDetailDataQuery-SQL%E6%B3%A8%E5%85%A5.py
- https://cn-sec.com/archives/2380528.html
- https://blog.csdn.net/qq_42067124/article/details/135274708
- https://www.4awl.net/13689.html
- https://cn-sec.com/archives/2471000.html
---

# 用友 U8 Cloud /servlet/~iufo/nc.itf.iufo.mobilereport.data.ReportDetailDataQuery SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fwgHkL_vn6dAO0wjPr3QGVXefBNX7SKQzyFF5weXf04xd_P8WlLton3OcD3dlbH2WCpJ-YQm7mEjHKArwp-gPCHvICVzuWu602d4J8CtW7gKApToeXb1m_IP4arVe1EG6tKmrgWQqGvpLB5PnuFevqL7ruYAXA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,两高一弱
- **影响产品**：用友U8 Cloud
- **收录日期**：2024-08-09
- **PoC 状态**：Not yet public

## 描述

用友U8 Cloud是用友推出的新一代云ERP,主要聚焦成长型、创新型企业，提供企业级云ERP整体解决方案。用友U8 Cloud /servlet/~iufo/nc.itf.iufo.mobilereport.data.ReportDetailDataQuery 接口处存在SQL注入漏洞，未授权的攻击者可以通过此漏洞获取数据库权限，进一步利用可导致服务器失陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/luck-ying/Library-POC/blob/master/%E7%94%A8%E5%8F%8B/%E7%94%A8%E5%8F%8BU8C-ReportDetailDataQuery-SQL%E6%B3%A8%E5%85%A5.py
- https://cn-sec.com/archives/2380528.html
- https://blog.csdn.net/qq_42067124/article/details/135274708
- https://www.4awl.net/13689.html
- https://cn-sec.com/archives/2471000.html
