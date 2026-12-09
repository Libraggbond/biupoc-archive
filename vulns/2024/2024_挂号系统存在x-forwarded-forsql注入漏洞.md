---
title: 挂号系统存在X-Forwarded-forSQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: ''
product: 挂号系统
published: '2024-09-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8inBaU9RWyOqDzsMzdjKf8K8FAmCtG6JuaMcpTk_uf8ooi0gPTs_nxSZdiTJ6eCdaYP3_yLyAabb5NWlnzi_KdfMZk_8iY4uEbtn
references: []
---

# 挂号系统存在X-Forwarded-forSQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8inBaU9RWyOqDzsMzdjKf8K8FAmCtG6JuaMcpTk_uf8ooi0gPTs_nxSZdiTJ6eCdaYP3_yLyAabb5NWlnzi_KdfMZk_8iY4uEbtn) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：挂号系统
- **收录日期**：2024-09-18
- **PoC 状态**：Not yet public

## 描述

挂号系统是医疗服务中不可或缺的一部分，旨在提高就医效率和优化资源配置。该系统通过线上或线下方式，如互联网、自助挂号机、电话等，为患者提供便捷的挂号服务。患者或家属可以随时随地预约挂号，节省了大量时间和精力。同时，挂号系统还提供了医生的排班信息、号源情况等，使患者能够更清楚地了解医疗资源情况。此外，挂号系统还采用了多种技术手段，如指纹识别、生物特征匹配等，以抑制非法倒号行为，保护患者的合法权益。总之，挂号系统是医疗服务信息化、智能化的重要体现，为患者提供了更加便捷、高效的医疗服务。 某厂商挂号系统存在X-Forwarded-forSQL注入漏洞，攻击者可以通过漏洞获取数据库内敏感信息甚至修改数据库内信息，危害极大。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
