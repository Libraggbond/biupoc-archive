---
title: 懒人网址导航页 /search.html SQL 注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: ''
product: 懒人网址导航页
published: '2024-11-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PEBNnpkIkG6xVHh6KNWqhZgnMOHZG50JR1sA_zaatLapvMb_JqsYLzVa_SsuyRddLseJvvPdLVA3HAtCPOWZc32bI7qUC-5-BGgnzKFC
references: []
---

# 懒人网址导航页 /search.html SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PEBNnpkIkG6xVHh6KNWqhZgnMOHZG50JR1sA_zaatLapvMb_JqsYLzVa_SsuyRddLseJvvPdLVA3HAtCPOWZc32bI7qUC-5-BGgnzKFC) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：懒人网址导航页
- **收录日期**：2024-11-08
- **PoC 状态**：Not yet public

## 描述

懒人网址导航系统是一种智能化的网址导航平台，旨在帮助用户快速找到所需的网址和资源。该系统提供了智能化的网址搜索和推荐功能，能够根据用户的搜索习惯和偏好推荐相关的网址和资源。同时，系统还提供了网址分类、网址收藏和网址分享等功能，方便用户管理和共享网址。懒人网址导航页 search.html 接口处存在SQL注入漏洞，未经身份验证的恶意攻击者利用 SQL 注入漏洞获取数据库中的信息（例如管理员后台密码、站点用户个人信息）之外，攻击者甚至可以在高权限下向服务器写入命令，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
