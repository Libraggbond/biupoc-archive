---
title: 天锐绿盾审批系统findModulePage存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 天锐绿盾
product: 天锐绿盾审批系统
published: '2025-09-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YF1oLPc5-Uc-kZ_VFm5l_O2_poyy0zfdZqnURjhXdFj6_-TuV3JRiw6HsSGiQZ-jP9Glijd-7I1m1cYiAHBNdB0oWDEZg0kfpZ4pQZ-RMLyaMzbOpXY
references:
- https://mrxn.net/jswz/trwfe-findModulePage-sqli.html
- https://ddpoc.com/DVB-2025-10130.html
- https://www.this-is-y.top/2025/09/02/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%BE%E5%AE%A1%E6%89%B9%E7%B3%BB%E7%BB%9F/
- https://cn-sec.com/archives/tag/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%BE
- https://avd.aliyun.com/product?prod=data_leakage_prevention_system&page=-9
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-01244
- https://www.gm7.org/archives/32778
---

# 天锐绿盾审批系统findModulePage存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YF1oLPc5-Uc-kZ_VFm5l_O2_poyy0zfdZqnURjhXdFj6_-TuV3JRiw6HsSGiQZ-jP9Glijd-7I1m1cYiAHBNdB0oWDEZg0kfpZ4pQZ-RMLyaMzbOpXY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：天锐绿盾审批系统
- **收录日期**：2025-09-03
- **PoC 状态**：Not yet public

## 描述

天锐绿盾审批系统是一款企业级的审批流程管理软件，由天锐公司开发。它提供了一套完整的审批流程管理解决方案，包括流程设计、流程审批、流程监控等功能。天锐绿盾审批系统支持多种审批类型，包括请假、报销、采购、合同审批等，可满足企业各种业务场景的审批需求。该系统还支持自定义审批流程和审批规则，用户可以根据自己的实际需求进行灵活配置。天锐绿盾审批系统具有高效、稳定、安全的特点，能够帮助企业提高工作效率，加强内部审批管理，并且提供了丰富的数据分析和报表功能，为企业决策提供有力的支持。天锐绿盾审批系统findModulePage存在SQL注入漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/trwfe-findModulePage-sqli.html
- https://ddpoc.com/DVB-2025-10130.html
- https://www.this-is-y.top/2025/09/02/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%BE%E5%AE%A1%E6%89%B9%E7%B3%BB%E7%BB%9F/
- https://cn-sec.com/archives/tag/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%BE
- https://avd.aliyun.com/product?prod=data_leakage_prevention_system&page=-9
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-01244
- https://www.gm7.org/archives/32778
