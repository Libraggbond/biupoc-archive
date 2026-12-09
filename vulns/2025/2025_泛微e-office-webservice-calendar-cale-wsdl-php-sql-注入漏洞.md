---
title: 泛微e-office /webservice/calendar/cale.wsdl.php SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,两高一弱2025
vendor: 泛微
product: 泛微e-office
published: '2025-08-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fnj7Nuu0GQfMfBvPingDd1Cc17C7X8aYN0qvqehbYFePxAcrJMz4eIiHgdLelGdWhKxWGQ5dwJlPpI3DLYMvSu7ADxEzP7hJRUPx5nMGzw7VCNaYOB6d
references:
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.10
- https://mrxn.net/jswz/eoffice-webservice-json-list-wsdl-sqli.html
- https://mrxn.net/jswz/eoffice-webservice-json-online_person-online_person-wsdl-sqli.html
- https://mrxn.net/jswz/eoffice-webservice-json-dept-wsdl-sqli.html
- https://mrxn.net/jswz/eoffice-webservice-json-attendance-attendance-wsdl-SaveAttendance-sqli.html
- https://mrxn.net/jswz/eoffice-webservice-json-login-wsdl-sqli.html
- https://mrxn.net/jswz/eoffice-webservice-json-mobile-wsdl-sqli.html
- https://mrxn.net/jswz/eoffice-webservice-json-notify-wsdl-sqli.html
- https://mrxn.net/jswz/eoffice-webservice-json-email-wsdl-sqli.html
- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2015-0125279
- https://stack.chaitin.com/vuldb/detail/9d4baa45-9e55-418f-b68f-bb10a9634999
---

# 泛微e-office /webservice/calendar/cale.wsdl.php SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fnj7Nuu0GQfMfBvPingDd1Cc17C7X8aYN0qvqehbYFePxAcrJMz4eIiHgdLelGdWhKxWGQ5dwJlPpI3DLYMvSu7ADxEzP7hJRUPx5nMGzw7VCNaYOB6d) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,两高一弱2025
- **影响产品**：泛微e-office
- **收录日期**：2025-08-22
- **PoC 状态**：Not yet public

## 描述

泛微e-office系统是一款标准、易用、快速部署上线的专业协同OA软件。泛微e-office /webservice/calendar/cale.wsdl.php 存在SQL注入漏洞，攻击者可以利用该漏洞获取数据库中的敏感信息（如管理员后台密码、用户个人信息等），甚至在高权限情况下向服务器写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.10
- https://mrxn.net/jswz/eoffice-webservice-json-list-wsdl-sqli.html
- https://mrxn.net/jswz/eoffice-webservice-json-online_person-online_person-wsdl-sqli.html
- https://mrxn.net/jswz/eoffice-webservice-json-dept-wsdl-sqli.html
- https://mrxn.net/jswz/eoffice-webservice-json-attendance-attendance-wsdl-SaveAttendance-sqli.html
- https://mrxn.net/jswz/eoffice-webservice-json-login-wsdl-sqli.html
- https://mrxn.net/jswz/eoffice-webservice-json-mobile-wsdl-sqli.html
- https://mrxn.net/jswz/eoffice-webservice-json-notify-wsdl-sqli.html
- https://mrxn.net/jswz/eoffice-webservice-json-email-wsdl-sqli.html
- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2015-0125279
- https://stack.chaitin.com/vuldb/detail/9d4baa45-9e55-418f-b68f-bb10a9634999
