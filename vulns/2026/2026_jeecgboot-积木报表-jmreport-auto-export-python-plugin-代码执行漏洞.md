---
title: JeecgBoot 积木报表 /jmreport/auto/export/python/plugin 代码执行漏洞
cve: ''
severity: 严重
type: 代码执行,热点
vendor: jeecg
product: ''
published: '2026-09-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_Z2FUH5bDeM9DKENu7ifZqXpydVrqWv0gvZwjDHfP3GQDkMjhpaJ1M3LkgUkTDwA4P-hvfkHWBUwfyP57o9qrGPFaoFxAZqDVNE4SnLqFwfnbsUuwEFD9lS2QzJatlCsm7pGFnM
references:
- https://gobysec.net/updates#
---

# JeecgBoot 积木报表 /jmreport/auto/export/python/plugin 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_Z2FUH5bDeM9DKENu7ifZqXpydVrqWv0gvZwjDHfP3GQDkMjhpaJ1M3LkgUkTDwA4P-hvfkHWBUwfyP57o9qrGPFaoFxAZqDVNE4SnLqFwfnbsUuwEFD9lS2QzJatlCsm7pGFnM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行,热点
- **收录日期**：2026-09-07
- **PoC 状态**：Not yet public

## 描述

JeecgBoot 是北京国炬信息技术有限公司推出的企业级低代码开发平台，提供在线表单、工作流、报表、权限管理、代码生成等能力，适用于政企信息化系统、业务管理平台和快速应用开发场景。其积木报表（JimuReport）组件 /jmreport/auto/export/python/plugin 接口存在未授权代码执行漏洞。攻击者无需登录即可利用该接口执行任意代码及系统命令，进而完全控制服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#
