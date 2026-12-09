---
title: OrangeHRM RepViewController.php 远程安全绕过漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: OrangeHRM
published: '2007-11-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LLX0lsrOPLqGnonZOU1pq9ypfgb4HZ7kV2b7ANOO3eCDf85ilumGRs0eB92Aw2HrRdyOT3RRz1YEWa7iNA6KOW4WRmuOgHVOSPC0D90u6n6dFp0
references: []
---

# OrangeHRM RepViewController.php 远程安全绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LLX0lsrOPLqGnonZOU1pq9ypfgb4HZ7kV2b7ANOO3eCDf85ilumGRs0eB92Aw2HrRdyOT3RRz1YEWa7iNA6KOW4WRmuOgHVOSPC0D90u6n6dFp0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：OrangeHRM
- **收录日期**：2007-11-10
- **PoC 状态**：Not yet public

## 描述

OrangeHRM版本之前的版本2.2.2中的lib/controllers/RepViewController.php的reDirect函数不能确认用户特权，远程攻击者可以借助未明向量获得对数据的访问权。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
