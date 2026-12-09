---
title: 网御上网行为管理系统 preview.php-远程代码执行
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: 网御上网行为管理系统
published: '2021-06-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/lPk1rMo9dOMpv-dA4JTrNEyCMHYdqFY9Tmj5vAXeG0YxgXBpZf99-flJDb-s0nri8t0XKqFgIHnzRx36K2dBTNawVLzckc6y74dSsgyqNiQvF6oIw4p5jw
references:
- https://www.ddpoc.com/DVB-2021-2512.html
---

# 网御上网行为管理系统 preview.php-远程代码执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lPk1rMo9dOMpv-dA4JTrNEyCMHYdqFY9Tmj5vAXeG0YxgXBpZf99-flJDb-s0nri8t0XKqFgIHnzRx36K2dBTNawVLzckc6y74dSsgyqNiQvF6oIw4p5jw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：网御上网行为管理系统
- **收录日期**：2021-06-10
- **PoC 状态**：Not yet public

## 描述

网御上网行为管理系统由于开发人员编写源码，没有针对代码中可执行的特殊函数入口做过滤，导致客户端可以提交恶意构造语句提交，并交由服务器端执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2512.html
