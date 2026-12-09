---
title: 用友NC /uapws/service/nc.itf.msgcenter.IMsgCenterWebService SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友NC
published: '2026-05-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6MyWZ9lVoBJ1LDZNo_GVYf0mtuCABslup_PtrJo3OEIj3zGqU7FUaYZiymuX3X-yfir82aoMyx4REbnQWMtylCKN-S93oEUIjj_SsImKnERkVBFBYRemrd6jeOHQ7jfc
references:
- https://mrxn.net/jswz/yonyou-nc-IMsgCenterWebService-resetInvacationInfoByUsercode-sqli.html
- https://www.gm7.org/archives/105696
- https://novysodope.github.io/2022/12/10/96/
- https://mrxn.net/jswz/yonyou-ncc-uapws-service-IBapIOService-getBapTableDatas-sqli.html
- https://mrxn.net/jswz/yonyou-ncc-uapws-service-IBapIOService-getBapTable-sqli.html
---

# 用友NC /uapws/service/nc.itf.msgcenter.IMsgCenterWebService SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6MyWZ9lVoBJ1LDZNo_GVYf0mtuCABslup_PtrJo3OEIj3zGqU7FUaYZiymuX3X-yfir82aoMyx4REbnQWMtylCKN-S93oEUIjj_SsImKnERkVBFBYRemrd6jeOHQ7jfc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友NC
- **收录日期**：2026-05-22
- **PoC 状态**：Not yet public

## 描述

用友NC（NC Enterprise）是用友公司推出的面向大型集团企业的企业管理软件，涵盖财务管理、供应链管理、人力资源管理、客户关系管理等多个业务模块，广泛应用于大型集团企业、政府机关、事业单位等组织。该系统采用Java EE架构，支持多组织、多币种、多会计准则等复杂业务场景。用友NC的 nc.itf.msgcenter.IMsgCenterWebService 接口存在SQL注入漏洞。攻击者可通过构造恶意SOAP请求，在string参数中注入SQL语句，利用Oracle Text函数ctxsys.drithsx.sn触发报错注入，获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-nc-IMsgCenterWebService-resetInvacationInfoByUsercode-sqli.html
- https://www.gm7.org/archives/105696
- https://novysodope.github.io/2022/12/10/96/
- https://mrxn.net/jswz/yonyou-ncc-uapws-service-IBapIOService-getBapTableDatas-sqli.html
- https://mrxn.net/jswz/yonyou-ncc-uapws-service-IBapIOService-getBapTable-sqli.html
