---
title: 青云客cms前台-SQL盲注
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 青云
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kgHqqDBcVN5Q1W48w_9f9ZRU_eMz4s6_E_455Xr2NvkiTj5_QruhNrSJ7N7rGW9NQd5eSOos3g
references:
- https://www.ddpoc.com/DVB-2021-1383.html
---

# 青云客cms前台-SQL盲注

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kgHqqDBcVN5Q1W48w_9f9ZRU_eMz4s6_E_455Xr2NvkiTj5_QruhNrSJ7N7rGW9NQd5eSOos3g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：青云
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】青云客 【漏洞描述】 当开启防灌水时(常量setup_feedback_limit不为0)，存在sql盲注，导致进入后台getshell。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1383.html
