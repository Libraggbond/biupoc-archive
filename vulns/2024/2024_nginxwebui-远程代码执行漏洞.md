---
title: nginxWebUI 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: ''
product: Gin
published: '2024-09-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FVZvVbPrZmaSsNBFH8ZC2LyM2qEel4HxpYhIgIJV4hz-zojfFMQg-FpH7VE6-upn_9hOQfsf2O6Yvy9NaOk
references: []
---

# nginxWebUI 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FVZvVbPrZmaSsNBFH8ZC2LyM2qEel4HxpYhIgIJV4hz-zojfFMQg-FpH7VE6-upn_9hOQfsf2O6Yvy9NaOk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：Gin
- **收录日期**：2024-09-23
- **PoC 状态**：Not yet public

## 描述

nginxWebUI是一款图形化管理nginx配置的工具，能通过网页快速配置nginx的各种功能，包括HTTP和TCP协议转发、反向代理、负载均衡、静态HTML服务器以及SSL证书的自动申请、续签和配置，配置完成后可以一键生成nginx.conf文件，并控制nginx使用此文件进行启动和重载。nginxWebUIgetAuth接口，使用了存在漏洞的国产框架Solon，导致存在fastjson反序列化漏洞，未授权攻击者可远程执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
