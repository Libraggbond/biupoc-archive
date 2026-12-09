---
title: 'hadoop-yarn-unauth: Hadoop Yarn Unauth'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Hadoop Yarn
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/unauthorized/hadoop-yarn-unauth.yaml
biupoc_url: https://poc.biu.life/ti/aM17--HN_JPQ8WCd8ZWk0WExLhRvApuq-Eh2KFQfDRhDiwNWcu2fX4PhNxmSrtn9B53zZORb
references:
- https://github.com/vulhub/vulhub/blob/master/hadoop/unauthorized-yarn/exploit.py
- https://risdenk.github.io/2018/12/04/apache-yarn-vulnerability-fud.html
- https://www.alibabacloud.com/blog/zero-day-attack-analysis-and-dissemination-method-disclosure-for-hadoop-yarn-rpc_598248
- https://www.trendmicro.com/en_us/research/21/g/threat-actors-exploit-misconfigured-apache-hadoop-yarn.html
- https://github.com/Al1ex/Hadoop-Yarn-ResourceManager-RCE
- https://www.rapid7.com/db/modules/exploit/linux/http/hadoop_unauth_exec/
- https://github.com/vulhub/vulhub/blob/master/hadoop/unauthorized-yarn/README.md
- https://www.tenable.com/plugins/nessus/117615
- https://www.invicti.com/web-application-vulnerabilities/hadoop-yarn-resourcemanager-publicly-accessible
- https://zgao.top/hadoop-yarn-rpc%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/
---

# hadoop-yarn-unauth: Hadoop Yarn Unauth

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aM17--HN_JPQ8WCd8ZWk0WExLhRvApuq-Eh2KFQfDRhDiwNWcu2fX4PhNxmSrtn9B53zZORb) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Hadoop Yarn
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

fofa: app="APACHE-hadoop-YARN"

## PoC

```yaml
id: hadoop-yarn-unauth

info:
  name: Hadoop Yarn Unauth
  author: p0wd3r,sharecast
  severity: high
  verified: true
  description: |-
    fofa: app="APACHE-hadoop-YARN"
  tags: hadoop,yarn,unauth
  created: 2024/01/17

rules:
  r0:
    request:
      method: GET
      path: /ws/v1/cluster/info
    expression: |
      response.status == 200 && 
      response.body.bcontains(b"resourceManagerVersionBuiltOn") && 
      response.body.bcontains(b"hadoopVersion")
  r1:
    request:
      method: GET
      path: /ws/v1/cluster/apps/new-application
    expression: response.status == 200 && response.body.bcontains(b"javax.ws.rs.WebApplicationException")
expression: r0() || r1()
```

独立文件：[`pocs/2025/2025_hadoop-yarn-unauth-hadoop-yarn-unauth.yaml`](../../pocs/2025/2025_hadoop-yarn-unauth-hadoop-yarn-unauth.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/unauthorized/hadoop-yarn-unauth.yaml
- https://github.com/vulhub/vulhub/blob/master/hadoop/unauthorized-yarn/exploit.py
- https://risdenk.github.io/2018/12/04/apache-yarn-vulnerability-fud.html
- https://www.alibabacloud.com/blog/zero-day-attack-analysis-and-dissemination-method-disclosure-for-hadoop-yarn-rpc_598248
- https://www.trendmicro.com/en_us/research/21/g/threat-actors-exploit-misconfigured-apache-hadoop-yarn.html
- https://github.com/Al1ex/Hadoop-Yarn-ResourceManager-RCE
- https://www.rapid7.com/db/modules/exploit/linux/http/hadoop_unauth_exec/
- https://github.com/vulhub/vulhub/blob/master/hadoop/unauthorized-yarn/README.md
- https://www.tenable.com/plugins/nessus/117615
- https://www.invicti.com/web-application-vulnerabilities/hadoop-yarn-resourcemanager-publicly-accessible
- https://zgao.top/hadoop-yarn-rpc%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/
