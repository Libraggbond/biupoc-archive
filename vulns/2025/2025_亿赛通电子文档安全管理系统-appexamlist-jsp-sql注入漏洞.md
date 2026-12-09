---
title: 亿赛通电子文档安全管理系统 AppExamList.jsp SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 亿赛通电子文档安全管理系统
published: '2025-08-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Tv_nS57VNRmPm0tkVegKmUh6E6Fv-9P0MG9KrvMmBedJXw2FuLMCpY3SWjY4lO8Gd3hiGJFhIrg5egwPB7ns1vL-MXjAIZiPxxaknrCZVh5Ji3l9J_hyX6Jl9QWgsswVpCI
references:
- https://mrxn.net/jswz/esafenet-AppExamList-sqli.html
- https://www.gm7.org/archives/33891
- https://security.zone.ci/secarticles/wx/489100.html
- https://cn-sec.com/archives/4941057.html
- https://ddpoc.com/DVB-2025-9842.html
- https://wiki.shikangsi.com/post/5930/
---

# 亿赛通电子文档安全管理系统 AppExamList.jsp SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Tv_nS57VNRmPm0tkVegKmUh6E6Fv-9P0MG9KrvMmBedJXw2FuLMCpY3SWjY4lO8Gd3hiGJFhIrg5egwPB7ns1vL-MXjAIZiPxxaknrCZVh5Ji3l9J_hyX6Jl9QWgsswVpCI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：亿赛通电子文档安全管理系统
- **收录日期**：2025-08-01
- **PoC 状态**：Not yet public

## 描述

亿赛通电子文档安全管理系统的AppExamList.jsp接口存在SQL注入漏洞。攻击者可以通过构造特定的POST请求，在多个参数如username、AppTate、startTime、endTime中注入恶意SQL代码，利用该漏洞对数据库执行任意SQL操作。攻击者可以通过注入WAITFORDELAY命令，导致数据库响应时间延迟，从而确认SQL注入的成功

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/esafenet-AppExamList-sqli.html
- https://www.gm7.org/archives/33891
- https://security.zone.ci/secarticles/wx/489100.html
- https://cn-sec.com/archives/4941057.html
- https://ddpoc.com/DVB-2025-9842.html
- https://wiki.shikangsi.com/post/5930/
