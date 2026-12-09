---
title: 用友 NC /uapws/service/nc.itf.bap.service.IBapIOService GetBapTable SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 用友
product: 用友NC
published: '2025-03-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/o_aXJDIoO2lKr_ajeILwlNVkWWdtPIcqaPY9-nSuw92UxbWn_cPKhERZCyajtcPa3zRYspsqkd0wbaEcANlzyNsAyOUiUelVywq_fDgoA8jsQFLl2Z_WD-EpN2sFORflj7JH1d8
references:
- https://mrxn.net/jswz/yonyou-ncc-uapws-service-IBapIOService-getBapTable-sqli.html
- https://mrxn.net/jswz/yonyou-ncc-uapws-service-IBapIOService-getBapTableDatas-sqli.html
- https://github.com/for-A1kaid/CodeAudit/blob/main/Code_Audit/nccloud.md
- https://nosec.org/m/share/5890.html
- https://github.com/j2ekim/YonyouNC_Tip
---

# 用友 NC /uapws/service/nc.itf.bap.service.IBapIOService GetBapTable SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/o_aXJDIoO2lKr_ajeILwlNVkWWdtPIcqaPY9-nSuw92UxbWn_cPKhERZCyajtcPa3zRYspsqkd0wbaEcANlzyNsAyOUiUelVywq_fDgoA8jsQFLl2Z_WD-EpN2sFORflj7JH1d8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：用友NC
- **收录日期**：2025-03-21
- **PoC 状态**：Not yet public

## 描述

用友NC是一款企业级ERP软件，提供财务会计、采购管理、销售管理、物料管理、生产计划和人力资源管理等模块，帮助企业实现数字化转型和高效管理。用友NC /uapws/service/nc.itf.bap.service.IBapIOService接口getBapTable&nbsp;方法存在SQL注入漏洞，攻击者可以通过该漏洞执行任意SQL语句，获取数据库中的敏感信息，甚至可能导致数据库被篡改或破坏。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-ncc-uapws-service-IBapIOService-getBapTable-sqli.html
- https://mrxn.net/jswz/yonyou-ncc-uapws-service-IBapIOService-getBapTableDatas-sqli.html
- https://github.com/for-A1kaid/CodeAudit/blob/main/Code_Audit/nccloud.md
- https://nosec.org/m/share/5890.html
- https://github.com/j2ekim/YonyouNC_Tip
