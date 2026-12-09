---
title: NginxWebUI /Adminpage/Remote/cmdOver 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: ''
product: NginxWebUI
published: '2026-07-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/o0dtUX1SBjs3hE7svG11SNBy6EnUcGhpNh6tRVSS1gLSDEckR5fX5Mmj8uOlMRFzN-p5T-1NAopwy7iUhqXv70UltCB_WFlCexQwEZ9TUYHzLQ
references:
- https://gobysec.net/updates#
---

# NginxWebUI /Adminpage/Remote/cmdOver 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/o0dtUX1SBjs3hE7svG11SNBy6EnUcGhpNh6tRVSS1gLSDEckR5fX5Mmj8uOlMRFzN-p5T-1NAopwy7iUhqXv70UltCB_WFlCexQwEZ9TUYHzLQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：NginxWebUI
- **收录日期**：2026-07-24
- **PoC 状态**：Not yet public

## 描述

NginxWebUI 是一款面向 Nginx 服务管理的 Web 可视化运维工具，提供站点配置、证书管理、反向代理、负载均衡、远程管理和在线发布等功能，常用于服务器 Nginx 配置集中化管理场景。NginxWebUI /Adminpage/Remote/cmdOver 接口存在命令执行漏洞，攻击者可通过该接口执行系统命令，获取服务器权限或进一步控制业务系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#
