---
title: Wavlink nightled.cgi 命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: Wavlink nightled.cgi
published: '2022-07-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FuFuTSzZYVAb0z3gchGLGgz0EQHF9hgedN8iIyY52ciqbj_TlBfzObyh4VW4rliAF2bQcINcJFUUFBxe2pqhpByV
references:
- https://www.ddpoc.com/DVB-2022-3735.html
---

# Wavlink nightled.cgi 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FuFuTSzZYVAb0z3gchGLGgz0EQHF9hgedN8iIyY52ciqbj_TlBfzObyh4VW4rliAF2bQcINcJFUUFBxe2pqhpByV) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：Wavlink nightled.cgi
- **收录日期**：2022-07-04
- **PoC 状态**：Not yet public

## 描述

一些Wavlink产品受到一个漏洞的影响，该漏洞可能允许未经身份验证的远程用户以root用户身份在Wavlink设备上执行任意命令。nightled.cgi文件的start_hour参数存在命令执行漏洞，攻击者可通过该漏洞获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2022-3735.html
