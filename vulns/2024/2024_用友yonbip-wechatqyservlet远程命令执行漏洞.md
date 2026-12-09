---
title: 用友YonBIP WeChatQyServlet远程命令执行漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: 用友
product: 用友YonBIP
published: '2024-07-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ugGHa5Gv0Oqi5lPm8QEKnOdSDidVruI8R2NAWGAgy073iznrn_PpjSiKkmotecQBuONROxD2zA7DQrwKFbWn0l_94HjdyKCl13H0Xrdw8w
references:
- https://www.ddpoc.com/DVB-2024-7550.html
---

# 用友YonBIP WeChatQyServlet远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ugGHa5Gv0Oqi5lPm8QEKnOdSDidVruI8R2NAWGAgy073iznrn_PpjSiKkmotecQBuONROxD2zA7DQrwKFbWn0l_94HjdyKCl13H0Xrdw8w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：用友YonBIP
- **收录日期**：2024-07-17
- **PoC 状态**：Not yet public

## 描述

用友NC Cloud及YonBIP系统WeChatQyServlet接口处存在JNDI注入漏洞，未经身份验证的攻击者可通过此漏洞可以在服务端执行任意命令，获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-7550.html
