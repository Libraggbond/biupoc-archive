---
title: 管e通零售移动管理系统软件 /enjoyRMIS_WS/WS/BaseInfo/CWSSurveyDef.asmx SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 管e通零售移动管理系统软件
published: '2025-11-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/OBCGyMsPHv1AzzaW5kSrRna7CdCrjkmA4f8D1YJat3A9PayTycybQ_v4lwKFBRVoZldGqokibG_NTgHlWlaujHG5F5jA1asZyhFg14zHtCvx6YLeLrgru4eM-ggyx6HKWHtDvBsAEtC3_qggAplP_VVnIfWac8KQaGA8URs
references:
- https://ddpoc.com/DVB-2025-10374.html
---

# 管e通零售移动管理系统软件 /enjoyRMIS_WS/WS/BaseInfo/CWSSurveyDef.asmx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OBCGyMsPHv1AzzaW5kSrRna7CdCrjkmA4f8D1YJat3A9PayTycybQ_v4lwKFBRVoZldGqokibG_NTgHlWlaujHG5F5jA1asZyhFg14zHtCvx6YLeLrgru4eM-ggyx6HKWHtDvBsAEtC3_qggAplP_VVnIfWac8KQaGA8URs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：管e通零售移动管理系统软件
- **收录日期**：2025-11-28
- **PoC 状态**：Not yet public

## 描述

管e通零售移动管理系统软件存在SQL注入漏洞。攻击者可以通过向/enjoyRMIS_WS/WS/BaseInfo/CWSSurveyDef.asmx接口发送特制的SOAP请求，利用SQL注入漏洞获取数据库信息，可能导致敏感数据泄露或数据库被篡改。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-10374.html
