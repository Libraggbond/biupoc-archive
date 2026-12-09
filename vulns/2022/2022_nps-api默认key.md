---
title: NPS api默认key
cve: ''
severity: 高危
type: 认证绕过/未认证
vendor: ''
product: NPS
published: '2022-07-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/EL3sXdxhUXx8YYoEcXjk-36Oh-2d7RPicPKGknU0he7Veh-Q4eksNA
references:
- https://www.ddpoc.com/DVB-2022-3788.html
---

# NPS api默认key

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EL3sXdxhUXx8YYoEcXjk-36Oh-2d7RPicPKGknU0he7Veh-Q4eksNA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：NPS
- **收录日期**：2022-07-26
- **PoC 状态**：Not yet public

## 描述

NPSapi接口支持使用authkey管理。默认为空，我们使用获取服务器时间的接口进行 MD5 加密，即可使用 API 认证接管 NPS

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2022-3788.html
