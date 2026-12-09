---
title: ZeroShell-远程命令执行
cve: ''
severity: 高危
type: 远程命令执行
vendor: zeroshell
product: Zeroshell
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LxwvmPHfwsV916XdVcdomYI53UBko1zg3D3q9D-F50cKnzdTJ3jClv4ARXndqSs19WxNfNaPKw
references:
- https://www.ddpoc.com/DVB-2021-773.html
---

# ZeroShell-远程命令执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LxwvmPHfwsV916XdVcdomYI53UBko1zg3D3q9D-F50cKnzdTJ3jClv4ARXndqSs19WxNfNaPKw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：Zeroshell
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】ZeroShell 【涉及版本】<= 2.0RC2 【漏洞描述】该系统/cgi-bin/kerbynet”url内存在未经身份验证即可利用的本地文件包含漏洞，在文件”/var/register/system/ldap/rootpw”中包含有明文的管理员密码，攻击者可利用此漏洞以root权限执行命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-773.html
