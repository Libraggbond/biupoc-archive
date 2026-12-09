---
title: 开源数据大屏 AJ-Report 产品 /dataSetParam/verification;swagger-ui/ 远程命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: ''
product: 开源数据大屏AJ-Report
published: '2024-05-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Sg8ZmO0WEGaFMXq-rEozoK2eq6r4Wq_tpLOlSRyGr9_CnAsg2bV1q1weTc_uqdHB3U4MbQ2QEObsWFxfIzu1Q58i_PiUDRA5AGNg0E1sXEorKY1QuVWTjdpwYkB0gtktyyh_fYxLGs3YxFI3wIxplK9rkKUp_TkekTBYEJiv
references:
- https://gobysec.net/updates#open-source
---

# 开源数据大屏 AJ-Report 产品 /dataSetParam/verification;swagger-ui/ 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Sg8ZmO0WEGaFMXq-rEozoK2eq6r4Wq_tpLOlSRyGr9_CnAsg2bV1q1weTc_uqdHB3U4MbQ2QEObsWFxfIzu1Q58i_PiUDRA5AGNg0E1sXEorKY1QuVWTjdpwYkB0gtktyyh_fYxLGs3YxFI3wIxplK9rkKUp_TkekTBYEJiv) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：开源数据大屏AJ-Report
- **收录日期**：2024-05-24
- **PoC 状态**：Not yet public

## 描述

AJ-Report是一个完全开源的BI平台，酷炫大屏展示，能随时随地掌控业务动态，让每个决策都有数据支撑。多数据源支持，内置mysql、elasticsearch、kudu等多种驱动，支持自定义数据集省去数据接口开发，支持17+种大屏组件，不会开发，照着设计稿也可以制作大屏。该平台可以通过post方式在validationRules参数对应值中进行命令执行，可以获得服务器权限，登陆管理后台接管大屏。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#open-source
