---
title: Apache Ranger /login 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: apache
product: Apache Ranger
published: '2026-06-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YA2TMZCUip_H34wc14Im3qAS22gOg--e7IxtHc2EY1F-sbsJrB9x1nq2VtWSgTzdOvGUYYWrADqd_CP6uaRgIi8o
references:
- https://docs.escape.tech/documentation/reference/vulnerabilities/ranger_default_login/
- https://github.com/apache/ranger
- https://stackoverflow.com/questions/56670237/what-is-the-default-ranger-admin-username-and-password-for-hortonworks-sandbox-h
- https://community.cloudera.com/t5/Support-Questions/Default-Password-for-Ranger-UI/m-p/387719
- https://ranger.apache.org/
---

# Apache Ranger /login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YA2TMZCUip_H34wc14Im3qAS22gOg--e7IxtHc2EY1F-sbsJrB9x1nq2VtWSgTzdOvGUYYWrADqd_CP6uaRgIi8o) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：Apache Ranger
- **收录日期**：2026-06-12
- **PoC 状态**：Not yet public

## 描述

Apache Ranger 是 Apache 软件基金会推出的开源数据安全管理框架，旨在为 Hadoop 生态系统提供集中式的数据访问控制、审计和加密管理能力。该产品通过统一的策略管理界面，为 HDFS、Hive、HBase、Kafka、Knox、Solr、Storm、YARN 等大数据组件提供细粒度的权限管控、行级与列级访问控制、动态数据脱敏以及完整的审计追踪功能，广泛应用于大数据平台、企业数据湖、金融、电信、政务等需要严格数据安全合规的行业场景。Apache Ranger /login 接口存在默认口令漏洞，攻击者可利用默认凭据登录管理控制台，获取数据访问策略管理权限，进而修改授权策略、获取敏感数据访问权限或破坏数据安全管控体系。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://docs.escape.tech/documentation/reference/vulnerabilities/ranger_default_login/
- https://github.com/apache/ranger
- https://stackoverflow.com/questions/56670237/what-is-the-default-ranger-admin-username-and-password-for-hortonworks-sandbox-h
- https://community.cloudera.com/t5/Support-Questions/Default-Password-for-Ranger-UI/m-p/387719
- https://ranger.apache.org/
