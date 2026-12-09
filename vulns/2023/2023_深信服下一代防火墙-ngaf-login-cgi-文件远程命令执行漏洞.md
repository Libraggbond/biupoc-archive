---
title: 深信服下一代防火墙 NGAF login.cgi 文件远程命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: 深信服
product: 深信服下一代防火墙NGAF
published: '2023-10-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BdzrXi5mg6AKAVS8HfBSS1Afv-mF67RPtHAi98qKpN3L7wJUgjf2IEX4-E5tVNc06ngynzh_GA-VbSxzEJATIQCySIuIyY2AMFxqLFy29WcHKELUPtzugVo5hEEI0oSNNUAjEA
references:
- https://gobysec.net/updates#Sangfor
---

# 深信服下一代防火墙 NGAF login.cgi 文件远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BdzrXi5mg6AKAVS8HfBSS1Afv-mF67RPtHAi98qKpN3L7wJUgjf2IEX4-E5tVNc06ngynzh_GA-VbSxzEJATIQCySIuIyY2AMFxqLFy29WcHKELUPtzugVo5hEEI0oSNNUAjEA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：深信服下一代防火墙NGAF
- **收录日期**：2023-10-10
- **PoC 状态**：Not yet public

## 描述

深信服下一代防火墙是一款以应用安全需求出发而设计的下一代应用防火墙。深信服下一代防火墙在 login.cgi 路径下，PHPSESSID 处存在命令执行漏洞。攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Sangfor
