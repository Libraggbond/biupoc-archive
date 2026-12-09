---
title: 宏景人力资源信息管理系统 loadhistroyorgtree 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 宏景
product: 宏景人力资源信息管理系统
published: '2023-12-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YMafZ1dtjU-1pvRo8_ctxj8yo2so89aAOkfVRrN_uHek-I73IY98zeExMPSI008Ohr9OzDIS6gBHlYIhkgrVdACo6ap7TsQWqFmGLbfm7zx6oPv8kQJu4vBdaf4jC-pui7TvLVnoPS4
references: []
---

# 宏景人力资源信息管理系统 loadhistroyorgtree 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YMafZ1dtjU-1pvRo8_ctxj8yo2so89aAOkfVRrN_uHek-I73IY98zeExMPSI008Ohr9OzDIS6gBHlYIhkgrVdACo6ap7TsQWqFmGLbfm7zx6oPv8kQJu4vBdaf4jC-pui7TvLVnoPS4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：宏景人力资源信息管理系统
- **收录日期**：2023-12-11
- **PoC 状态**：Not yet public

## 描述

宏景e-HR 2020中发现了一个被列为严重的漏洞。受此问题影响的是文件/w_selfservice/oauthservlet/%2e./.%2e/general/inform/org/loadhistroyorgtree的一些未知功能 组件登录界面。 对参数parentid 的操作会导致sql 注入。 攻击可能是远程发起的。 该漏洞已向公众披露并可能被使用。 VDB-247358 是分配给此漏洞的标识符。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
