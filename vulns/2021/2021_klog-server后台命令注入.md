---
title: KLog Server后台命令注入
cve: ''
severity: 严重
type: 远程命令执行
vendor: klogserver
product: KLog Server
published: '2021-12-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/UB2JV4GmV4vX5YhYCBfjXQFhPQxWsPv_0_VW7LkfOmJfl0yLt0VyMYrsvSV4AedS5T48mS8gtmM
references:
- https://www.ddpoc.com/DVB-2021-3099.html
---

# KLog Server后台命令注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UB2JV4GmV4vX5YhYCBfjXQFhPQxWsPv_0_VW7LkfOmJfl0yLt0VyMYrsvSV4AedS5T48mS8gtmM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：KLog Server
- **收录日期**：2021-12-07
- **PoC 状态**：Not yet public

## 描述

KLog是ZhaoKaiQiang（KLog）个人开发者的一款用于安卓开发的日志工具。该工具主要功能为打印行号、函数调用、Json解析、XML解析、点击跳转、Log信息保存等功能。KLog Server through2.4.1存在命令注入漏洞，该漏洞源于程序允许通过认证的命令注入。async.php在源参数的原始值上调用shell_exec()。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-3099.html
