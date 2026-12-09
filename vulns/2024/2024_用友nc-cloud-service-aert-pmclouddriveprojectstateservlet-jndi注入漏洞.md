---
title: 用友NC Cloud /service/~aert/PMCloudDriveProjectStateServlet JNDI注入漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: 用友
product: 用友NC
published: '2024-03-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/sGYDGyokhTWhLZKcVojqX4x88_QDPyO02DemXjVZOSeZEx8dsexF73besD_c79vbDH6eO0K9FoZAMpJjCspGGLb0wUGQzlCUDKTArROKU9hEYG0ub_veHjS4T1bQciWZgTWo
references:
- https://www.ddpoc.com/DVB-2024-6388.html
---

# 用友NC Cloud /service/~aert/PMCloudDriveProjectStateServlet JNDI注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sGYDGyokhTWhLZKcVojqX4x88_QDPyO02DemXjVZOSeZEx8dsexF73besD_c79vbDH6eO0K9FoZAMpJjCspGGLb0wUGQzlCUDKTArROKU9hEYG0ub_veHjS4T1bQciWZgTWo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：用友NC
- **收录日期**：2024-03-11
- **PoC 状态**：Not yet public

## 描述

用友NC Cloud及YonBIP系统PMCloudDriveProjectStateServlet.class接口处存在JNDI注入漏洞，未经身份验证的攻击者可通过此漏洞可以在服务端执行任意命令，获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6388.html
