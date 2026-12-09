---
title: 金蝶EAS /pdfViewLocal.jsp 文件读取漏洞
cve: ''
severity: 中危
type: 文件读取,两高一弱
vendor: 金蝶
product: 金蝶EAS
published: '2024-08-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IawJ1IkUps5W0yvwvPPxqkighAacN6hbBl9xEMbpnH4R7qwGnCjMPWVO0tVM8_bDrSC1TVwQxM2lC_SDYa6IvUv0XbggMxfgpQ
references: []
---

# 金蝶EAS /pdfViewLocal.jsp 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IawJ1IkUps5W0yvwvPPxqkighAacN6hbBl9xEMbpnH4R7qwGnCjMPWVO0tVM8_bDrSC1TVwQxM2lC_SDYa6IvUv0XbggMxfgpQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：文件读取,两高一弱
- **影响产品**：金蝶EAS
- **收录日期**：2024-08-16
- **PoC 状态**：Not yet public

## 描述

金蝶EAS 为集团型企业提供功能全面、性能稳定、扩展性强的数字化平台，帮助企业链接外部产业链上下游，实现信息共享、风险共担，优化生态圈资源配置，构筑产业生态的护城河，同时打通企业内部价值链的数据链条，实现数据不落地，管理无断点，支撑“横向到边”财务业务的一体化协同和“纵向到底”集团战略的一体化管控，帮助企业强化核心竞争力。&nbsp;&nbsp;金蝶EAS pdfviewlocal接口处存在任意文件读取漏洞，未经身份验证的攻击者可通过该漏洞读取系统重要文件（如数据库配置文件、系统配置文件）、数据库配置文件等等，导致网站处于极度不安全状态。&nbsp;&nbsp;

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
