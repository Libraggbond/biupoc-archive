---
title: 山石网科云鉴主机安全管理系统 getMessageSettingAction.php 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: ''
product: 山石网科云鉴主机安全管理系统
published: '2024-07-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Pdj1PT8cib2PtjOXDSXxlIgV8YS5cBUK92bglGVJ7C_uRH2nAYqXMVKUG-2R1LiEgqVFJkfjX0WRmKCKHATMA5CI14n2O8K20ujh5X2X1cvhklPZvJzmpgHAiX1wg5sukvfwqj7ZI0sfvFAel9WU0Sg54ig
references:
- https://gobysec.net/updates#HillStone
---

# 山石网科云鉴主机安全管理系统 getMessageSettingAction.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Pdj1PT8cib2PtjOXDSXxlIgV8YS5cBUK92bglGVJ7C_uRH2nAYqXMVKUG-2R1LiEgqVFJkfjX0WRmKCKHATMA5CI14n2O8K20ujh5X2X1cvhklPZvJzmpgHAiX1wg5sukvfwqj7ZI0sfvFAel9WU0Sg54ig) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：山石网科云鉴主机安全管理系统
- **收录日期**：2024-07-10
- **PoC 状态**：Not yet public

## 描述

山石网科云鉴主机安全管理系统是山石网科旗下一款围绕主机检测、响应、预防的管理系统。山石网科云鉴主机安全管理系统 getMessageSettingAction.php 存在命令执行漏洞。攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#HillStone
