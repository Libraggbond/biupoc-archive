---
title: Teltonika RUT9XX 路由器hotspotlogin.cgi页面uamip参数-远程命令执行
cve: ''
severity: 高危
type: 远程命令执行
vendor: ''
product: Teltonika RUT9XX
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xEN9v3YP8V4h9qGGKdmtNN1nVOdngecl7pYawLlhR4hbOAofJh4rxYfUVAPQCgu_bwAAFQY1IjknD6kN43jvb6OnBr7fo75HKcg8UPy12-7mrc_KaNEDXuFH_-0uBUIqngTdBoCrVw2O
references:
- https://www.ddpoc.com/DVB-2021-656.html
---

# Teltonika RUT9XX 路由器hotspotlogin.cgi页面uamip参数-远程命令执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xEN9v3YP8V4h9qGGKdmtNN1nVOdngecl7pYawLlhR4hbOAofJh4rxYfUVAPQCgu_bwAAFQY1IjknD6kN43jvb6OnBr7fo75HKcg8UPy12-7mrc_KaNEDXuFH_-0uBUIqngTdBoCrVw2O) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：Teltonika RUT9XX
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Teltonika 路由器 【涉及版本】Teltonika 路由器 【漏洞描述】 Teltonika路由器多个型号存在未授权远程命令执行。当路由器固件低于00.04.233时，管理页面autologin.cgi和hotspotlogin.cgi页面里面的多个参数存在命令执行。攻击者通过输入分隔符即可执行命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-656.html
