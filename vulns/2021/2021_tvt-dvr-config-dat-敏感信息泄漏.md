---
title: TVT DVR config.dat-敏感信息泄漏
cve: ''
severity: 低危
type: 信息泄漏
vendor: ''
product: DVR
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pPSaGY3M8hr3sD63e1ZUsLn3DdmjJBuh-JdYFO7M4phI1srLHt8dZWJPcmKCV_AhBfCq3eDW6MgUJnFh4Xg
references:
- https://www.ddpoc.com/DVB-2021-1590.html
---

# TVT DVR config.dat-敏感信息泄漏

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pPSaGY3M8hr3sD63e1ZUsLn3DdmjJBuh-JdYFO7M4phI1srLHt8dZWJPcmKCV_AhBfCq3eDW6MgUJnFh4Xg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：信息泄漏
- **影响产品**：DVR
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】TVT DVR 【涉及版本】config.dat 【漏洞描述】 TVT TD-2308SS-BDVR和可能运行固件版本的其他型号3.2.0.P-3520A-00包含目录遍历漏洞。袭击者可以使用目录遍历下载关键文件，如包含web凭据的设备的config.dat文件接口。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1590.html
