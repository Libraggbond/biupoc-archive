---
title: appex-lotapp应用交付系统static_arp_list_action.php sysArpEth参数-命令执行
cve: ''
severity: 高危
type: 远程命令执行
vendor: ''
product: appex lotapp
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TfSmU_OC99ldYDmdiog2zW2NWzwvAq7JSMzK5HuaKgmnYfchRw1mpMP3he9cM6q7AL1yAnL41M50qk-4k0GXd1pxpkODFtAte76JugqFFf3_rchFzG-pvs1BSjYKTcvxG_j1MPZAcH0WgN00q7lVKQ
references:
- https://www.ddpoc.com/DVB-2021-816.html
---

# appex-lotapp应用交付系统static_arp_list_action.php sysArpEth参数-命令执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TfSmU_OC99ldYDmdiog2zW2NWzwvAq7JSMzK5HuaKgmnYfchRw1mpMP3he9cM6q7AL1yAnL41M50qk-4k0GXd1pxpkODFtAte76JugqFFf3_rchFzG-pvs1BSjYKTcvxG_j1MPZAcH0WgN00q7lVKQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：appex lotapp
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】appex-lotapp应用交付系统 【漏洞描述】该系统/acc/bindipmac/static_arp_list_action.php文件sysArpEth参数导致命令执行漏洞，可在服务器上执行任意命令，写入后门，从而入侵服务器，获取服务器的管理员权限，危害巨大。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-816.html
