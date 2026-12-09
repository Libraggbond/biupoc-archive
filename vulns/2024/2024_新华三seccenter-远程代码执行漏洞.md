---
title: 新华三SecCenter 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: 新华三SecCenter
published: '2024-09-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/saaIY_8jk4pDxGZyU4p5sfGx7aPt0QlB6JOcRhrSo0zGpOgyGwsGBNtHFuOalVQrFpOD7X3bqVIDB1s1frDJ_xZgYPoyDQ
references: []
---

# 新华三SecCenter 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/saaIY_8jk4pDxGZyU4p5sfGx7aPt0QlB6JOcRhrSo0zGpOgyGwsGBNtHFuOalVQrFpOD7X3bqVIDB1s1frDJ_xZgYPoyDQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：新华三SecCenter
- **收录日期**：2024-09-26
- **PoC 状态**：Not yet public

## 描述

SecCenter采用shiro作为鉴权管理的框架，包含/menupage/countMasterSigFile的uri不会经过后续shiro的检查，存在鉴权绕过。从而可以访问queryUserInfo方法获得用户的明文密码。SecCenter部署了一个restapi的服务位于9999端口，负责接收skynet服务的命令并执行。在skynet服务的sysUpgrade模块中，upgrade接口会调用cloudops服务的/admin/upgrade接口。其中filename未作任何过滤，存在命令执行漏洞。首先通过menupage模块的鉴权绕过获取管理员的明文密码，然后利用后台的sysUpgrade模块实现命令注入。影响版本：SecCenter SMP E1112及之后至E1115H01（不含）之前

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
