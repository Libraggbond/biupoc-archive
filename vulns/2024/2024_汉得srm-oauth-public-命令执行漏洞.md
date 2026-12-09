---
title: 汉得SRM /oauth/public 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行,HW-2024
vendor: ''
product: 汉得SRM
published: '2024-11-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/38kVq0bsYOew8KxYi71u8H9ttuAIca3YcUp-5ZO6dwB9UPtd71WMim8sWkijkr7tt_yxCbGKyrsKiV4dM3Ja1K1xr59r
references:
- https://gobysec.net/updates#HanSRM
---

# 汉得SRM /oauth/public 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/38kVq0bsYOew8KxYi71u8H9ttuAIca3YcUp-5ZO6dwB9UPtd71WMim8sWkijkr7tt_yxCbGKyrsKiV4dM3Ja1K1xr59r) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行,HW-2024
- **影响产品**：汉得SRM
- **收录日期**：2024-11-08
- **PoC 状态**：Not yet public

## 描述

甄云SRM云平台是由上海甄云信息科技有限公司开发的一款专为企业采购数字化转型而设计的云平台。该产品以企业采购管理为核心,通过数字化手段提升采购效率，降低采购成本，增强供应链的透明度和合规性。致力于为企业提供从需求到寻源、订单到对账开票的全采购流程管理，全面覆盖企业全品类采购。甄云SRM平台存在SpEL表达式注入漏洞，该漏洞源于系统能够解析/oauth/public后路径中的SpEL表达式，导致攻击者能够利用该漏洞执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#HanSRM
