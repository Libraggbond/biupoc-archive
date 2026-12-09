---
title: Panalog日志系统远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: Panalog
published: '2021-04-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/KSIvIrQMC_N41B02Vjrja17MEmdc0djYgECef7jUmu9D1rm5VRYSXW2EftOvwQ1TWDn9Nau7PJ2Sr-MqlG0zM9agzqbqKA
references:
- https://www.ddpoc.com/DVB-2021-2430.html
---

# Panalog日志系统远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KSIvIrQMC_N41B02Vjrja17MEmdc0djYgECef7jUmu9D1rm5VRYSXW2EftOvwQ1TWDn9Nau7PJ2Sr-MqlG0zM9agzqbqKA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：Panalog
- **收录日期**：2021-04-28
- **PoC 状态**：Not yet public

## 描述

Panabit日志审计系统可以收集来自用户的所有日志数据,包括Session数据、事件数据和身份数据,并对数据进行有效的加工处理,处理方式包括排名、分布、趋势和相似性。该设备存在远程命令执行漏洞，黑客可以获取系统账号密码等，从而控制整个服务器：获取数据、修改数据、删除数据等

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2430.html
