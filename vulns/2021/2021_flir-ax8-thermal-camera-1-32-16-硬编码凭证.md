---
title: FLIR AX8 Thermal Camera 1.32.16-硬编码凭证
cve: ''
severity: 中危
type: 密码硬编码
vendor: ''
product: FLIR AX8 Thermal Camera
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TjCQyWLPRjtJfrBRoELAB24YSV8fSn82c3o78nzv38wK7B4nT-yI0Km5dG60LnUs0xImGdyA7snOn_3W_Caqqh0tp1fwTkdw
references:
- https://www.ddpoc.com/DVB-2021-228.html
---

# FLIR AX8 Thermal Camera 1.32.16-硬编码凭证

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TjCQyWLPRjtJfrBRoELAB24YSV8fSn82c3o78nzv38wK7B4nT-yI0Km5dG60LnUs0xImGdyA7snOn_3W_Caqqh0tp1fwTkdw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：密码硬编码
- **影响产品**：FLIR AX8 Thermal Camera
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】FLIR AX8 Thermal Camera 【涉及版本】FLIR AX8 Thermal Camera 1.32.16 【漏洞描述】 FLIRAX8 Thermal Camera1.32.16设备在其Linux发行版中使用了硬编码和凭证。这些凭证集(SSH)不能通过相机的任何正常操作进行更改。攻击者可以利用这一点通过使用web面板的默认凭证登录或获取漏洞shell访问。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-228.html
