---
title: HttpFileServer 2.3.x-远程命令执行
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: HTTP
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pNzaN21Er5Pi3o1XvLyOShtqn-MmCiqD_6-A6ggP_Q6my_FUA6g_Mwd9OUOXiEqsc8RRQJ3Vp6iqKJ-9rqs6bl80
references:
- https://www.ddpoc.com/DVB-2021-288.html
---

# HttpFileServer 2.3.x-远程命令执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pNzaN21Er5Pi3o1XvLyOShtqn-MmCiqD_6-A6ggP_Q6my_FUA6g_Mwd9OUOXiEqsc8RRQJ3Vp6iqKJ-9rqs6bl80) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：HTTP
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】HttpFileServer 【涉及版本】HttpFileServer 2.3.x 【漏洞描述】 HTTP FileServer是一款专为个人用户所设计的HTTP文件服务器，它提供虚拟档案系统，支持新增、移除虚拟档案资料夹等。 Rejetto HTTP File Server2.3c及之前版本中的parserLib.pas文件中的‘findMacroMarker’函数中存在安全漏洞，该漏洞源于parserLib.pas文件没有正确处理空字节。远程攻击者可借助搜索操作中的‘%00’序列利用该漏洞执行任意程序。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-288.html
