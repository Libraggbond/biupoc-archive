---
title: Apache ActiveMQ Artemis Console存在默认账号密码
cve: ''
severity: 高危
type: 弱口令
vendor: apache
product: Apache ActiveMQ Artemis Console
published: '2025-08-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5Vx3loHBcHG6Zp1MnhzdKSSsCzKd0izkRoymKj1cfJLwzrTkAZyv-e1aK5DacUepAtVD9bCCQcyazrxcbyFQYNWloxfMuqCFyYXhC548UrNx8A
references:
- https://www.ddpoc.com/DVB-2025-10016.html
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/default-logins/activemq/activemq-artemis-default-login.yaml
- https://pentest-tools.com/vulnerabilities-exploits/apache-activemq-artemis-console-default-login_27314
- https://artemis.apache.org/components/artemis/documentation/latest/management-console.html
- https://stackoverflow.com/questions/75058836/how-to-change-the-default-admin-password-in-activemq-artemis
- https://www.acunetix.com/vulnerabilities/web/apache-activemq-default-administrative-credentials/
- https://access.redhat.com/solutions/3716391
- https://artemis.apache.org/components/artemis/documentation/latest/security.html
---

# Apache ActiveMQ Artemis Console存在默认账号密码

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5Vx3loHBcHG6Zp1MnhzdKSSsCzKd0izkRoymKj1cfJLwzrTkAZyv-e1aK5DacUepAtVD9bCCQcyazrxcbyFQYNWloxfMuqCFyYXhC548UrNx8A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：弱口令
- **影响产品**：Apache ActiveMQ Artemis Console
- **收录日期**：2025-08-25
- **PoC 状态**：Not yet public

## 描述

Apache ActiveMQ Artemis Console存在默认账号密码，攻击者可以登录后台获取敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-10016.html
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/default-logins/activemq/activemq-artemis-default-login.yaml
- https://pentest-tools.com/vulnerabilities-exploits/apache-activemq-artemis-console-default-login_27314
- https://artemis.apache.org/components/artemis/documentation/latest/management-console.html
- https://stackoverflow.com/questions/75058836/how-to-change-the-default-admin-password-in-activemq-artemis
- https://www.acunetix.com/vulnerabilities/web/apache-activemq-default-administrative-credentials/
- https://access.redhat.com/solutions/3716391
- https://artemis.apache.org/components/artemis/documentation/latest/security.html
