---
title: EmpireCMS商品评分插件rate.php-SQL注入
cve: ''
severity: 中危
type: SQL注入
vendor: ''
product: EmpireCMS
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/HmxLdRMlprV7h_eUIzh-rv8lvkELU7pYxRLeo66-Gq47X59g_W8R8lNE5M8bK93036Tng9P3sU2YI6TA_RNwrNVtJ4RejLr3
references:
- https://www.ddpoc.com/DVB-2021-219.html
---

# EmpireCMS商品评分插件rate.php-SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HmxLdRMlprV7h_eUIzh-rv8lvkELU7pYxRLeo66-Gq47X59g_W8R8lNE5M8bK93036Tng9P3sU2YI6TA_RNwrNVtJ4RejLr3) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：EmpireCMS
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】帝国CMS(EmpireCMS) 【漏洞描述】 由于对参数的变量未作初始化检测导致 pf\rate.php 和 pf\ratemovie.php中变量 $id 存在注入风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-219.html
