---
title: 用友NC registerServlet JNDI 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: 用友
product: 用友NC
published: '2024-05-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/D4J7QgOnvpVzoVCYLq8j4Gjzs4HJOFCvbHyA-MCE5YWnLHZwNMa9VLkfUCSyQpU9o0c5lTcVVwt4P1ORnwHT0zcSZc83DtkgDdRsiQAZrf-s
references:
- https://www.ddpoc.com/DVB-2024-7090.html
---

# 用友NC registerServlet JNDI 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/D4J7QgOnvpVzoVCYLq8j4Gjzs4HJOFCvbHyA-MCE5YWnLHZwNMa9VLkfUCSyQpU9o0c5lTcVVwt4P1ORnwHT0zcSZc83DtkgDdRsiQAZrf-s) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：用友NC
- **收录日期**：2024-05-11
- **PoC 状态**：Not yet public

## 描述

用友NC registerServlet 接口处存在JNDI远程代码执行漏洞，未经身份验证的远程攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-7090.html
