---
title: Pentaho /pentaho/j_spring_security_check 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: spring
product: Pentaho
published: '2026-04-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dRDiqXSDtdnj-AZexh-Ez2OgRgpGcIfIaSLrlTxZkvgEmlcUQrgs3zzeg4Go-kyQZYr145-C0GEoY2-cQK2rXcckuZOMYW6ba2YOqhD4xcc
references:
- https://s4e.io/tools/pentaho-default-login-scanner
- https://github.com/pentaho/pentaho-platform/issues/5463
- https://www.rapid7.com/db/modules/exploit/multi/http/pentaho_business_server_authbypass_and_ssti/
- https://seclists.org/fulldisclosure/2021/Nov/13
- https://docs.huihoo.com/pentaho/pentaho-business-analytics/4.5/security_guide.pdf
- https://infosecwriteups.com/remote-code-execution-in-pentaho-business-server-d5abb6529f73
- https://www.exploit-db.com/exploits/51350
---

# Pentaho /pentaho/j_spring_security_check 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dRDiqXSDtdnj-AZexh-Ez2OgRgpGcIfIaSLrlTxZkvgEmlcUQrgs3zzeg4Go-kyQZYr145-C0GEoY2-cQK2rXcckuZOMYW6ba2YOqhD4xcc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：Pentaho
- **收录日期**：2026-04-10
- **PoC 状态**：Not yet public

## 描述

Pentaho是Hitachi Vantara公司开发的企业级商业智能（BI）和数据分析平台，提供数据集成、OLAP分析、报表设计、数据挖掘、仪表盘可视化、ETL数据处理和大数据分析等核心功能，采用Spring Security框架进行身份认证和权限管理，广泛应用于企业财务分析、运营监控、销售报表和政府数据决策等场景。Pentaho默认管理员凭据为admin:password，攻击者可利用该默认凭据登录系统，获取企业敏感数据、修改报表配置、注入恶意ETL脚本，造成严重的数据泄露和安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://s4e.io/tools/pentaho-default-login-scanner
- https://github.com/pentaho/pentaho-platform/issues/5463
- https://www.rapid7.com/db/modules/exploit/multi/http/pentaho_business_server_authbypass_and_ssti/
- https://seclists.org/fulldisclosure/2021/Nov/13
- https://docs.huihoo.com/pentaho/pentaho-business-analytics/4.5/security_guide.pdf
- https://infosecwriteups.com/remote-code-execution-in-pentaho-business-server-d5abb6529f73
- https://www.exploit-db.com/exploits/51350
