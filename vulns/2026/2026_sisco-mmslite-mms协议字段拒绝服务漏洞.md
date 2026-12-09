---
title: SISCO MMSLite MMS协议字段拒绝服务漏洞
cve: ''
severity: 高危
type: 拒绝服务
vendor: ''
product: ''
published: '2026-09-23 15:10:46'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/swaNVlGc2Vw4AJSR8evVDXk1gWYf4O4_bFt40wcI0LlwnYi4M-Piq8YCYfGcBl1fcLJJU9nNVNQQ3CQw88XKIPq3TyUg3kw
references:
- https://stack.chaitin.com/vuldb/detail/ab019e9c-80f6-4431-aaff-fef7249eb6b2
---

# SISCO MMSLite MMS协议字段拒绝服务漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/swaNVlGc2Vw4AJSR8evVDXk1gWYf4O4_bFt40wcI0LlwnYi4M-Piq8YCYfGcBl1fcLJJU9nNVNQQ3CQw88XKIPq3TyUg3kw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：拒绝服务
- **收录日期**：2026-09-23 15:10:46
- **PoC 状态**：Not yet public

## 描述

MMSLite 是美国 SISCO 公司基于 IEC 61850 标准开发的通讯组件库，用于智能电子设备的 MMS 协议交互。SISCO MMS 协议某字段存在拒绝服务漏洞。向采用 MMSLite 开发的设备发送 MMS-Write 服务中某个字段 Length 值为 0 的畸形报文后，可导致设备 MMS 模块崩溃，MMS 协议对应 102 端口无法连通。102 端口中断后，主站将无法继续通过 MMS 采集数据或下发控制指令。该问题已由 CNVD 向厂商通报。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/ab019e9c-80f6-4431-aaff-fef7249eb6b2
