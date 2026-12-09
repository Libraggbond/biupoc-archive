---
title: D-Link service.cgi远程命令执行漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: d-link
product: D-Link
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/viHX6-fhpjlaHtjzeemHB4dIr8Lzwe_0gNBa-LBgBFoAmXjamACqiishJFUlXQWGBi4_xEEKcCEZGRM7YdEFILWzvfy9
references:
- https://www.ddpoc.com/DVB-2021-2042.html
---

# D-Link service.cgi远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/viHX6-fhpjlaHtjzeemHB4dIr8Lzwe_0gNBa-LBgBFoAmXjamACqiishJFUlXQWGBi4_xEEKcCEZGRM7YdEFILWzvfy9) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：D-Link
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

D-Link DIR 615/645/815路由器1.03及之前的固件版本存在远程命令执行漏洞。该漏洞是由于service.cgi中拼接了HTTPPOST请求中的数据，造成后台命令拼接，导致可执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2042.html
