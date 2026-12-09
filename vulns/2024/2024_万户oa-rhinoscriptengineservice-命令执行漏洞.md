---
title: 万户OA /RhinoScriptEngineService 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: 万户
product: 万户OA
published: '2024-07-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DSRyZzRVbxz_N9lf-QmiGZIvmH4ExuossZ4pj56EAbZL12PQzdpmrVHiagIXbEfH6cmzDLuBdkSh8VJolgahrDPAPF-W9ofCW2ebZUSBYTI
references:
- https://gobysec.net/updates#Wanhu
---

# 万户OA /RhinoScriptEngineService 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DSRyZzRVbxz_N9lf-QmiGZIvmH4ExuossZ4pj56EAbZL12PQzdpmrVHiagIXbEfH6cmzDLuBdkSh8VJolgahrDPAPF-W9ofCW2ebZUSBYTI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：万户OA
- **收录日期**：2024-07-12
- **PoC 状态**：Not yet public

## 描述

万户ezOFFICE协同管理平台涵盖门户自定义平台、信息知识平台管理、系统管理平台功能，它以工作流引擎为底层服务，以通讯沟通平台为交流手段，以门户自定义平台为信息推送显示平台，为用户提供集成的协同工作环境。万户ezOFFICE协同管理平台 RhinoScriptEngineService 接口存在命令执行漏洞，攻击者可以通过构造payload实现远程命令执行、写入后门甚至控制服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Wanhu
