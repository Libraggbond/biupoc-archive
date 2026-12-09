---
title: 昂捷商业连锁管理信息系统 /WebForms/RptViewer.aspx 服务器端请求伪造漏洞
cve: ''
severity: 高危
type: 服务器端请求伪造
vendor: ''
product: 昂捷商业连锁管理信息系统
published: '2026-05-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/K7arOstTnXRUkS6FDnsbQO_g5YnNonSaDid12yuOY4wlWs2fqAK1asHcSaN7WEuA0C7c5s1j51b1CvdczK2fd6wA3xrSZFsXlZfCfC_nF4_vG4A_pHjHGbEmGwp2QJrEa-Xl0u9meBVlIoOiraLsVaRZu2tFDBM
references:
- https://www.ddpoc.com/DVB-2025-9831.html
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://cn-sec.com/archives/4313822.html
- https://www.gm7.org/archives/32778
---

# 昂捷商业连锁管理信息系统 /WebForms/RptViewer.aspx 服务器端请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/K7arOstTnXRUkS6FDnsbQO_g5YnNonSaDid12yuOY4wlWs2fqAK1asHcSaN7WEuA0C7c5s1j51b1CvdczK2fd6wA3xrSZFsXlZfCfC_nF4_vG4A_pHjHGbEmGwp2QJrEa-Xl0u9meBVlIoOiraLsVaRZu2tFDBM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：服务器端请求伪造
- **影响产品**：昂捷商业连锁管理信息系统
- **收录日期**：2026-05-09
- **PoC 状态**：Not yet public

## 描述

昂捷商业连锁管理信息系统是昂捷科技有限公司推出的一款面向连锁零售企业的综合管理平台，集成了进销存管理、会员管理、财务管理、供应链管理等功能，广泛应用于超市、便利店、百货商场等零售业态。昂捷商业连锁管理信息系统 /WebForms/RptViewer.aspx 接口存在服务器端请求伪造漏洞，攻击者可通过构造恶意的 ReportServer 参数使服务器向内网或外部任意地址发送HTTP请求。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-9831.html
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://cn-sec.com/archives/4313822.html
- https://www.gm7.org/archives/32778
