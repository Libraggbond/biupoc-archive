---
title: nginxWebUI runCmd 远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: Gin
published: '2023-06-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/b_f69WlW-riRDG_mwaBE8I2BonyTrbTu1P576NCydRRUSyCN_QjE2dK7K86_Fc-rnkulPq8-LQUYHC8s4yuwaQvk-yrO
references:
- https://www.ddpoc.com/DVB-2023-4556.html
---

# nginxWebUI runCmd 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/b_f69WlW-riRDG_mwaBE8I2BonyTrbTu1P576NCydRRUSyCN_QjE2dK7K86_Fc-rnkulPq8-LQUYHC8s4yuwaQvk-yrO) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：Gin
- **收录日期**：2023-06-25
- **PoC 状态**：Not yet public

## 描述

nginxWebUI是一款图形化管理nginx配置得工具, 可以使用网页来快速配置nginx的各项功能。nginxWebUI runCmd接口存在远程命令执行漏洞，攻击者通过漏洞可以获取到服务器权限，执行任意命令

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-4556.html
