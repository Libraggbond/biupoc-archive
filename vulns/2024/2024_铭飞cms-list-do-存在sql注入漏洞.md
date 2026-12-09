---
title: 铭飞CMS list.do 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 铭飞CMS
published: '2024-04-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/lm-7d_hbVIC0yTymgLwEi82EUKhOX9dLRNsSqJ43oyjd-CMPIRuxbk_KBFdDis2EWVf7PwrD7AFFIPUktK50RxoN
references:
- https://www.ddpoc.com/DVB-2024-6990.html
---

# 铭飞CMS list.do 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lm-7d_hbVIC0yTymgLwEi82EUKhOX9dLRNsSqJ43oyjd-CMPIRuxbk_KBFdDis2EWVf7PwrD7AFFIPUktK50RxoN) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：铭飞CMS
- **收录日期**：2024-04-30
- **PoC 状态**：Not yet public

## 描述

由于铭飞CMS文章列表接口content/list.do中的sqlWhere参数缺少对外部输入SQL语句的验证，未经身份验证的攻击者可利用该漏洞获取数据库敏感数据，进一步利用可获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6990.html
