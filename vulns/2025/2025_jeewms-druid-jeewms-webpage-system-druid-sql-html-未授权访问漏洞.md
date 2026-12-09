---
title: JeeWMS druid /jeewms/webpage/system/druid/sql.html 未授权访问漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: jeewms
product: JeeWMS
published: '2025-05-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wujwo9QvChEbvt4LX2vsxfROnywlQpWbrpXOMvA3AiV1ydWteadm63ZSPJ8WfNV-OmtFGXyBbAGgEE7CbYOAHQ-ihgIkEMg4Bldkxi1XLB4a3xQcEOD4Fe_pm0IQg5Q
references:
- https://mrxn.net/jswz/JeeWMS-druid-unauth-accept.html
- https://www.ddpoc.com/DVB-2025-9120.html
- https://nvd.nist.gov/vuln/detail/CVE-2024-12347
- https://cvefeed.io/vuln/detail/CVE-2024-12347
- https://github.com/CyberSecAI/cwe_agent_assign_reports_2025/blob/main/cve/CVE-2024-12347/CVE-2024-12347_report.md
- https://cert.kenet.or.ke/index.php/cve-2024-12347-guangzhou-huayi-intelligent-technology-jeewms-druid-monitoring-interface
- https://vuldb.com/?id.287267
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Druid/Druid%20%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E/
- https://blog.csdn.net/nice1/article/details/154761714
- https://www.moonsec.com/4101.html
---

# JeeWMS druid /jeewms/webpage/system/druid/sql.html 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wujwo9QvChEbvt4LX2vsxfROnywlQpWbrpXOMvA3AiV1ydWteadm63ZSPJ8WfNV-OmtFGXyBbAGgEE7CbYOAHQ-ihgIkEMg4Bldkxi1XLB4a3xQcEOD4Fe_pm0IQg5Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：JeeWMS
- **收录日期**：2025-05-16
- **PoC 状态**：Not yet public

## 描述

JeeWMS 是基于Java全栈技术打造的智能仓储中枢系统，具备多形态仓储场景深度适配能力（兼容3PL第三方物流与厂内物流双模式）。JeeWMS 存在 druid&nbsp;未授权访问，未授权攻击者可利用此漏洞获取系统如sql语句、url链接、Session等敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/JeeWMS-druid-unauth-accept.html
- https://www.ddpoc.com/DVB-2025-9120.html
- https://nvd.nist.gov/vuln/detail/CVE-2024-12347
- https://cvefeed.io/vuln/detail/CVE-2024-12347
- https://github.com/CyberSecAI/cwe_agent_assign_reports_2025/blob/main/cve/CVE-2024-12347/CVE-2024-12347_report.md
- https://cert.kenet.or.ke/index.php/cve-2024-12347-guangzhou-huayi-intelligent-technology-jeewms-druid-monitoring-interface
- https://vuldb.com/?id.287267
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Druid/Druid%20%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E/
- https://blog.csdn.net/nice1/article/details/154761714
- https://www.moonsec.com/4101.html
