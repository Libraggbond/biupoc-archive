---
title: 麒麟传书(kylin-ipmsg)远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: apache
product: kylin
published: '2022-11-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jcvjza1kexCe_E0Lr00GD9bvbsirplhO5dbI5yq_9bumFSFmNXHcCfBi9WasR0Fv9ZuNKjnHdrlfBi1aiFvvfmcfmrknV8iO66oHNA
references:
- https://www.ddpoc.com/DVB-2022-4137.html
---

# 麒麟传书(kylin-ipmsg)远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jcvjza1kexCe_E0Lr00GD9bvbsirplhO5dbI5yq_9bumFSFmNXHcCfBi9WasR0Fv9ZuNKjnHdrlfBi1aiFvvfmcfmrknV8iO66oHNA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：kylin
- **收录日期**：2022-11-11
- **PoC 状态**：Not yet public

## 描述

麒麟传书(kylin-ipmsg)是局域网内的文字、文件和文件夹传输工具，在银河麒麟桌面操作系统 V10SP1中内置。该程序小于或者等于1.1.23的版本中存在远程命令执行漏洞，可导致远程获取操作系统权限，执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2022-4137.html
