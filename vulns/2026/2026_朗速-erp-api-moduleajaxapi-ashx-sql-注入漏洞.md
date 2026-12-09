---
title: 朗速 ERP /Api/ModuleAjaxApi.ashx SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 朗速ERP
published: '2026-05-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/rqRjCty9ar1Ao1PKTDTFya50qpnQNSM1NdPHrXZsrU_v88y2FlT9yoTJrhiXmlN0w-9zSNBYN8OZZF1BwFB5ToPCU3tGAlTYEG5f
references:
- https://security.zone.ci/secarticles/wx/536561.html
- https://mp.weixin.qq.com/s/M-xCURHnR13DR-jajwYI9Q
- https://www.gm7.org/archives/42941
- https://wy876.github.io/SecAlerts/
- https://github.com/adysec/POC
---

# 朗速 ERP /Api/ModuleAjaxApi.ashx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rqRjCty9ar1Ao1PKTDTFya50qpnQNSM1NdPHrXZsrU_v88y2FlT9yoTJrhiXmlN0w-9zSNBYN8OZZF1BwFB5ToPCU3tGAlTYEG5f) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：朗速ERP
- **收录日期**：2026-05-22
- **PoC 状态**：Not yet public

## 描述

朗速ERP是成都朗速科技有限公司开发的一款企业资源计划管理系统，提供生产管理、供应链管理、财务管理、人力资源管理、客户关系管理等核心功能，广泛应用于制造业、商贸流通、工程项目等行业。朗速ERP的 /Api/ModuleAjaxApi.ashx 接口存在SQL注入漏洞，攻击者可通过billType参数构造恶意SQL语句，利用CONVERT函数进行基于错误的SQL注入，获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://security.zone.ci/secarticles/wx/536561.html
- https://mp.weixin.qq.com/s/M-xCURHnR13DR-jajwYI9Q
- https://www.gm7.org/archives/42941
- https://wy876.github.io/SecAlerts/
- https://github.com/adysec/POC
