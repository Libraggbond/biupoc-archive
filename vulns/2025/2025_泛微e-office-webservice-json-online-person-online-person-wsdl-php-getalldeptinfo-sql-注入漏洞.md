---
title: 泛微E-Office /webservice-json/online_person/online_person.wsdl.php GetAllDeptInfo SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,AI
vendor: 泛微
product: 泛微E Office
published: '2025-03-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MuSpeFzy6tBCje2XFrXuc-m5kwW0EvCJda02EICd25C5JktZ0-t88YaG_FzP0e-WsLIFDKQsxQKt7v5aNC9qmpldP1e2eUj6WM4Ae2rxH4sBH-oMMFRq41U2-K1s1h3ji31qb7jjZ41X0Ax_-g
references:
- https://mrxn.net/jswz/eoffice-webservice-json-online_person-online_person-wsdl-sqli.html
- https://mrxn.net/jswz/eoffice-webservice-json-dept-wsdl-sqli.html
- https://github.com/emadshanab/goby-poc/blob/main/Weaver-E-Office-SQL-Injection-Vulnerability-(CNVD-2022-43246).json
- https://stack.chaitin.com/vuldb/detail/9d4baa45-9e55-418f-b68f-bb10a9634999
---

# 泛微E-Office /webservice-json/online_person/online_person.wsdl.php GetAllDeptInfo SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MuSpeFzy6tBCje2XFrXuc-m5kwW0EvCJda02EICd25C5JktZ0-t88YaG_FzP0e-WsLIFDKQsxQKt7v5aNC9qmpldP1e2eUj6WM4Ae2rxH4sBH-oMMFRq41U2-K1s1h3ji31qb7jjZ41X0Ax_-g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,AI
- **影响产品**：泛微E Office
- **收录日期**：2025-03-21
- **PoC 状态**：Not yet public

## 描述

泛微E-Office是一款标准化的协同OA办公软件，旨在为企业提供移动化、无纸化、数字化的办公平台。该漏洞存在于泛微E-Office的 /webservice-json/online_person/online_person.wsdl.php 接口中，攻击者可以通过SQL注入获取数据库中的敏感信息（如管理员后台密码、用户个人信息），甚至在高权限下向服务器写入命令，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/eoffice-webservice-json-online_person-online_person-wsdl-sqli.html
- https://mrxn.net/jswz/eoffice-webservice-json-dept-wsdl-sqli.html
- https://github.com/emadshanab/goby-poc/blob/main/Weaver-E-Office-SQL-Injection-Vulnerability-(CNVD-2022-43246).json
- https://stack.chaitin.com/vuldb/detail/9d4baa45-9e55-418f-b68f-bb10a9634999
