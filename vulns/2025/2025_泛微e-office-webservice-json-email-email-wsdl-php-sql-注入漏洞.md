---
title: 泛微e-office /webservice-json/email/email.wsdl.php SQL 注入漏洞
cve: ''
severity: 高危
type: AI,SQL注入
vendor: 泛微
product: 泛微e-office
published: '2025-04-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/isk_9DTnK2KozwIzUlMCmi0xjOUgGvKoEdgInc9KUH913pqKv7RcHOr5LR4vjIAGc86k3odEzPW3uNvdO5Veb-PgJyDFrxu4TjpeAov8KZ9w-D5HPMO12jo
references:
- https://mrxn.net/jswz/eoffice-webservice-json-email-wsdl-sqli.html
- https://github.com/emadshanab/goby-poc/blob/main/Weaver-E-Office-SQL-Injection-Vulnerability-(CNVD-2022-43246).json
- https://stack.chaitin.com/vuldb/detail/9d4baa45-9e55-418f-b68f-bb10a9634999
- https://mrxn.net/jswz/eoffice-webservice-json-list-wsdl-sqli.html
- https://mrxn.net/jswz/eoffice-webservice-json-login-wsdl-sqli.html
- https://mrxn.net/jswz/eoffice-webservice-json-mobile-wsdl-sqli.html
- https://www.ddpoc.com/DVB-2025-8951.html
- https://www.cnblogs.com/AtesetEnginner/p/13185614.html
- https://download.xray.cool/vul/453vul.pdf
---

# 泛微e-office /webservice-json/email/email.wsdl.php SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/isk_9DTnK2KozwIzUlMCmi0xjOUgGvKoEdgInc9KUH913pqKv7RcHOr5LR4vjIAGc86k3odEzPW3uNvdO5Veb-PgJyDFrxu4TjpeAov8KZ9w-D5HPMO12jo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：AI,SQL注入
- **影响产品**：泛微e-office
- **收录日期**：2025-04-03
- **PoC 状态**：Not yet public

## 描述

泛微E-Office是一款标准化的协同 OA 办公软件，泛微协同办公产品系列成员之一,实行通用化产品设计，充分贴合企业管理需求，本着简洁易用、高效智能的原则，为企业快速打造移动化、无纸化、数字化的办公平台。泛微e-office email.wsdl.php 接口处存在SQL注入漏洞，未经身份验证的恶意攻击者利用 SQL 注入漏洞获取数据库中的信息（例如管理员后台密码、站点用户个人信息）之外，攻击者甚至可以在高权限下向服务器写入命令，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/eoffice-webservice-json-email-wsdl-sqli.html
- https://github.com/emadshanab/goby-poc/blob/main/Weaver-E-Office-SQL-Injection-Vulnerability-(CNVD-2022-43246).json
- https://stack.chaitin.com/vuldb/detail/9d4baa45-9e55-418f-b68f-bb10a9634999
- https://mrxn.net/jswz/eoffice-webservice-json-list-wsdl-sqli.html
- https://mrxn.net/jswz/eoffice-webservice-json-login-wsdl-sqli.html
- https://mrxn.net/jswz/eoffice-webservice-json-mobile-wsdl-sqli.html
- https://www.ddpoc.com/DVB-2025-8951.html
- https://www.cnblogs.com/AtesetEnginner/p/13185614.html
- https://download.xray.cool/vul/453vul.pdf
