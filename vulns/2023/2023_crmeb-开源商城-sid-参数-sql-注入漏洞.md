---
title: CRMEB 开源商城 sid 参数 SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: crmeb
product: CRMEB
published: '2023-10-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5R76NDMzphqegdixX-tji4nkByXmr0TJX806MmO-7tLQmMaoCfOii60o5PYRxQzLb-QgkKJhRV9bdZhIgOuLiUeOYPdkpvUOjg
references:
- https://www.ddpoc.com/DVB-2023-5232.html
---

# CRMEB 开源商城 sid 参数 SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5R76NDMzphqegdixX-tji4nkByXmr0TJX806MmO-7tLQmMaoCfOii60o5PYRxQzLb-QgkKJhRV9bdZhIgOuLiUeOYPdkpvUOjg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：CRMEB
- **收录日期**：2023-10-09
- **PoC 状态**：Not yet public

## 描述

CRMEB打通版v4是免费开源商城系统，UINAPP+thinkphp6框架商城.CRMEB打通版/api/products路径下的sid参数存在未经过滤的SQL语句拼接导致SQL注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5232.html
