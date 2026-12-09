---
title: 齐治堡垒机 /tui_download.php 路径存在远程命令执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: Qishi Fort Gateway
published: '2023-06-12 18:17:16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Q3e5qgg-a0nU805Ucrb_HraX0fPgzTw7uE1F_L-hMvpk7WayIystxDWxxHVd5LCk0tmaGwsKK5xewKcgRV4eSDuMcdDAe6yJWmj76QyakQ9ZzwrNX1QNbDzZb2ayjxtGtw
references: []
---

# 齐治堡垒机 /tui_download.php 路径存在远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Q3e5qgg-a0nU805Ucrb_HraX0fPgzTw7uE1F_L-hMvpk7WayIystxDWxxHVd5LCk0tmaGwsKK5xewKcgRV4eSDuMcdDAe6yJWmj76QyakQ9ZzwrNX1QNbDzZb2ayjxtGtw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Qishi Fort Gateway
- **收录日期**：2023-06-12 18:17:16
- **PoC 状态**：Not yet public

## 描述

齐治堡垒机 tui_download.php文件，未进行权限检查，导致无需登录即可访问页面。变量过滤不严，导致远程命令执行漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
