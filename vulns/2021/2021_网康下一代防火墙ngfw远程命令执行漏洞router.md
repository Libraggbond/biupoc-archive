---
title: 网康下一代防火墙NGFW远程命令执行漏洞router
cve: ''
severity: 严重
type: 远程命令执行
vendor: 网康
product: 下一代防火墙
published: '2021-09-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WFXoZUW5-JEREYAiWhsPY-JXeZ4uIMnzvjQwtL8KOlj7p-pZgpODhN0W516kYEPLYLtCfeKjeOw3husoyH2RxN4yyvHpGcw0vgeH0H_972scscZ5WQ
references:
- https://www.ddpoc.com/DVB-2021-2821.html
---

# 网康下一代防火墙NGFW远程命令执行漏洞router

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WFXoZUW5-JEREYAiWhsPY-JXeZ4uIMnzvjQwtL8KOlj7p-pZgpODhN0W516kYEPLYLtCfeKjeOw3husoyH2RxN4yyvHpGcw0vgeH0H_972scscZ5WQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：下一代防火墙
- **收录日期**：2021-09-23
- **PoC 状态**：Not yet public

## 描述

网康下一代防火墙NGFW远程命令执行漏洞，远程攻击者可利用该漏洞可以向控制服务器远程执行命令。可以进行sudo/opt/vyatta/nsbin/sudo-web/vyatta-op-direct-run [任意命令] 提权到root

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2821.html
