---
title: 泛微E-Office online_person.wsdl.php SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 泛微
product: 泛微E-Office
published: '2025-03-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/r5Ofy-0Utd3pWghwKJRpj40bmEerrJ2IvD9x_j9haMFqu9b4S44nxQDMnLOkgj9y5UG0JvaUJDLkyA7qcLNSWYWVT4JIRtYTHaSyXezV3ZDD
references:
- https://mrxn.net/jswz/eoffice-webservice-json-online_person-online_person-wsdl-sqli.html
- https://www.h3c.com/cn/d_202504/2407353_30003_0.htm
- https://update.nsfocus.com/update/listNewNfbDetail/v/ips7.0
- https://mrxn.net/tag/%E6%B3%9B%E5%BE%AE
- https://stack.chaitin.com/vuldb/detail/9d4baa45-9e55-418f-b68f-bb10a9634999
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://github.com/Mr-xn/Penetration_Testing_POC
---

# 泛微E-Office online_person.wsdl.php SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/r5Ofy-0Utd3pWghwKJRpj40bmEerrJ2IvD9x_j9haMFqu9b4S44nxQDMnLOkgj9y5UG0JvaUJDLkyA7qcLNSWYWVT4JIRtYTHaSyXezV3ZDD) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：泛微E-Office
- **收录日期**：2025-03-28
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/eoffice-webservice-json-online_person-online_person-wsdl-sqli.html
- https://www.h3c.com/cn/d_202504/2407353_30003_0.htm
- https://update.nsfocus.com/update/listNewNfbDetail/v/ips7.0
- https://mrxn.net/tag/%E6%B3%9B%E5%BE%AE
- https://stack.chaitin.com/vuldb/detail/9d4baa45-9e55-418f-b68f-bb10a9634999
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://github.com/Mr-xn/Penetration_Testing_POC
