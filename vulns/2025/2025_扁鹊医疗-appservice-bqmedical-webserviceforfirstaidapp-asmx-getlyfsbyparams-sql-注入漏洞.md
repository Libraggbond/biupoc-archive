---
title: 扁鹊医疗 /AppService/BQMedical/WebServiceForFirstaidApp.asmx/GetLyfsByParams SQL 注入漏洞
cve: ''
severity: 严重
type: AI,HW-2025,SQL注入
vendor: ''
product: 扁鹊医疗
published: '2025-07-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vQ65ZwggVydutOgz9EdqizCCTTgnB1IWDi2hGnEcvELVdhHr9rysOJRnFpzWhUHiKBVh7CiiZDOsLaH0MY8m72rxJeMpWLjgketxp7zIq_9Eqjt8J4wmYFz1AfTDCiu5SE7v4f-Oi1cP71DBg-yANMbs6N7U
references:
- https://cve.imfht.com/detail/CVE-2025-34162
- https://ddpoc.com/DVB-2025-9312.html
- https://github.com/kk12-30/2025hvv
- https://nosec.org/m/share/5888.html
- https://cn-sec.com/archives/4160402.html
- https://avd.aliyun.com/detail?id=AVD-2025-34162
- https://www.tutusec.com/2115.html
---

# 扁鹊医疗 /AppService/BQMedical/WebServiceForFirstaidApp.asmx/GetLyfsByParams SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vQ65ZwggVydutOgz9EdqizCCTTgnB1IWDi2hGnEcvELVdhHr9rysOJRnFpzWhUHiKBVh7CiiZDOsLaH0MY8m72rxJeMpWLjgketxp7zIq_9Eqjt8J4wmYFz1AfTDCiu5SE7v4f-Oi1cP71DBg-yANMbs6N7U) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：AI,HW-2025,SQL注入
- **影响产品**：扁鹊医疗
- **收录日期**：2025-07-03
- **PoC 状态**：Not yet public

## 描述

扁鹊飞救智能急救与质控系统是飞救医疗科技（北京）有限公司研发的，集生命体征数据实时采集与远程传输、院前急救电子病历、现场监控、远程诊断程序。该漏洞存在于扁鹊医疗系统的接口 /AppService/BQMedical/WebServiceForFirstaidApp.asmx/GetLyfsByParams 中，攻击者可以通过构造恶意的SQL语句，利用该漏洞获取数据库中的敏感信息，可能导致数据泄露和系统被入侵。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2025-34162
- https://ddpoc.com/DVB-2025-9312.html
- https://github.com/kk12-30/2025hvv
- https://nosec.org/m/share/5888.html
- https://cn-sec.com/archives/4160402.html
- https://avd.aliyun.com/detail?id=AVD-2025-34162
- https://www.tutusec.com/2115.html
