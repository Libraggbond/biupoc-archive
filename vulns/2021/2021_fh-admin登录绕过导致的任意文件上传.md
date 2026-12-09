---
title: FH Admin登录绕过导致的任意文件上传
cve: ''
severity: 严重
type: 任意文件上传
vendor: ''
product: FH Admin
published: '2021-07-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/HKkOaZylXqHSGKp9gKWpWOxMvjHKbzc-j9Ep5fG0wEvlJbVCMGBpaFJ_CzD45XfhZCkYsemP8Ly_u3nYlaEfFDBcff4ltAEu67E
references:
- https://www.ddpoc.com/DVB-2021-2610.html
---

# FH Admin登录绕过导致的任意文件上传

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HKkOaZylXqHSGKp9gKWpWOxMvjHKbzc-j9Ep5fG0wEvlJbVCMGBpaFJ_CzD45XfhZCkYsemP8Ly_u3nYlaEfFDBcff4ltAEu67E) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：任意文件上传
- **影响产品**：FH Admin
- **收录日期**：2021-07-23
- **PoC 状态**：Not yet public

## 描述

FH Admin是一款java快速开发平台，适用于快速搭建平台，该平台存在shiro登录绕过漏洞，攻击者可通过该漏洞上传任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2610.html
