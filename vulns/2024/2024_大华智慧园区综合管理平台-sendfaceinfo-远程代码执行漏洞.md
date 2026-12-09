---
title: 大华智慧园区综合管理平台 sendFaceInfo 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程命令执行,反序列化漏洞
vendor: 大华
product: 大华智慧园区综合管理平台
published: '2024-02-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kkjKnB9NNPaC2Ieoemyv0T03UNWZw_J5W_3PAVVpTtyMCoemIv0QLtatQsxYtW8lRSei31pHrz2PIsnaK58qPaC_IFZ_LokFXHmfy-GTDWW9LFLIf6ndPSFwFNZDl3aTDvmTDB0
references:
- https://www.ddpoc.com/DVB-2024-6130.html
---

# 大华智慧园区综合管理平台 sendFaceInfo 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kkjKnB9NNPaC2Ieoemyv0T03UNWZw_J5W_3PAVVpTtyMCoemIv0QLtatQsxYtW8lRSei31pHrz2PIsnaK58qPaC_IFZ_LokFXHmfy-GTDWW9LFLIf6ndPSFwFNZDl3aTDvmTDB0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行,反序列化漏洞
- **影响产品**：大华智慧园区综合管理平台
- **收录日期**：2024-02-06
- **PoC 状态**：Not yet public

## 描述

由于大华智慧园区综合管理平台使用了存在漏洞的FastJson组件,未经身份验证的攻击者可利用/CardSolution/card/face/sendFaceInfo接口发送恶意的序列化数据执行任意指令，造成代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6130.html
