---
title: 泛微OA_web/careerapply/HrmCareerApplyPerView.jsp参数注入
cve: ''
severity: 高危
type: SQL注入
vendor: 泛微
product: 泛微OA
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PT6b1Qo7F7asuj4NmuB5uBqWJ56VE4fAMhVu0IXREL3L_ttv3XvaLjBf1Gb8U-Iob8O-RwCSpHC4isgj9rFPy-sJqs2zs4uEZD7xDEUQ3sWkDw
references:
- https://www.ddpoc.com/DVB-2021-2167.html
---

# 泛微OA_web/careerapply/HrmCareerApplyPerView.jsp参数注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PT6b1Qo7F7asuj4NmuB5uBqWJ56VE4fAMhVu0IXREL3L_ttv3XvaLjBf1Gb8U-Iob8O-RwCSpHC4isgj9rFPy-sJqs2zs4uEZD7xDEUQ3sWkDw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：泛微OA
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

早期的泛微OA7在/web/careerapply/HrmCareerApplyPerView.jsp接口存在未授权访问和SQL注入，参数id存在SQL注入漏洞，攻击者可以通过此漏洞获取系统数据库中敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2167.html
