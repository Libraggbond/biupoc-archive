---
title: 'docker-remote-api-unauth: Docker remote api Unauth'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Docker
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/docker-remote-api-unauth.yaml
biupoc_url: https://poc.biu.life/ti/gf8j5Tj9FGtOFlYmQbEMPg3XOA5u6FiytOZ8uwNej9FbRBRNfI3PPyaJ0J5yeR-QWz-QmIcvWZzdXwUBhh0
references:
- https://github.com/vulhub/vulhub/blob/master/docker/unauthorized-rce/README.md
- https://wiki.teamssix.com/cloudnative/docker/docker-remote-api-unauth-escape
- https://github.com/rapid7/metasploit-framework/issues/6881
- https://www.trendmicro.com/en_us/research/24/j/attackers-target-exposed-docker-remote-api-servers-with-perfctl-.html
- https://www.invicti.com/web-application-vulnerabilities/docker-engine-api-is-accessible-without-authentication
- https://b1ngz.github.io/docker-remote-api-unauth-exploit/
- https://medium.com/@cloudsectraining/abusing-docker-remote-api-bef6a099cfd3
- https://www.tenable.com/plugins/nessus/124029
- https://www.itpro.com/security/exploitation-of-docker-remote-api-servers-has-reached-a-critical-level
- https://blackhat.com/docs/us-17/thursday/us-17-Cherny-Well-That-Escalated-Quickly-How-Abusing-The-Docker-API-Led-To-Remote-Code-Execution-Same-Origin-Bypass-And-Persistence_wp.pdf
---

# docker-remote-api-unauth: Docker remote api Unauth

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gf8j5Tj9FGtOFlYmQbEMPg3XOA5u6FiytOZ8uwNej9FbRBRNfI3PPyaJ0J5yeR-QWz-QmIcvWZzdXwUBhh0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Docker
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

该未授权访问漏洞是因为 Docker remote api 可执行docker命令，获取信息从官方文档可以看出，该接口是目的是取代docker 命令界面，通过url操作docker。而Docker swarm是docker下的分布化应用的本地集群，在开放2375监听集群容器时，就会调用这个apifofa: protocol="docker"

## PoC

```yaml
id: docker-remote-api-unauth

info:
  name: Docker remote api Unauth
  author: zan8in
  severity: critical
  description: |-
    该未授权访问漏洞是因为 Docker remote api 可执行docker命令，获取信息
    从官方文档可以看出，该接口是目的是取代docker 命令界面，通过url操作docker。
    而Docker swarm是docker下的分布化应用的本地集群，在开放2375监听集群容器时，就会调用这个api
    fofa: protocol="docker"
  tags: docker,remote,unauth
  created: 2023/05/16

rules:
  r0:
    request:
      method: GET
      path: /version
    expression: response.status == 200 && response.body.bcontains(b'"MinAPIVersion":') && response.body.bcontains(b'"Version":') && response.body.bcontains(b'"ApiVersion":')
  r1:
    request:
      method: GET
      path: /containers/json
    expression: response.status == 200 && response.body.bcontains(b'<title>GPON Home Gateway</title>')
expression: r1()
```

独立文件：[`pocs/2025/2025_docker-remote-api-unauth-docker-remote-api-unauth.yaml`](../../pocs/2025/2025_docker-remote-api-unauth-docker-remote-api-unauth.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/docker-remote-api-unauth.yaml
- https://github.com/vulhub/vulhub/blob/master/docker/unauthorized-rce/README.md
- https://wiki.teamssix.com/cloudnative/docker/docker-remote-api-unauth-escape
- https://github.com/rapid7/metasploit-framework/issues/6881
- https://www.trendmicro.com/en_us/research/24/j/attackers-target-exposed-docker-remote-api-servers-with-perfctl-.html
- https://www.invicti.com/web-application-vulnerabilities/docker-engine-api-is-accessible-without-authentication
- https://b1ngz.github.io/docker-remote-api-unauth-exploit/
- https://medium.com/@cloudsectraining/abusing-docker-remote-api-bef6a099cfd3
- https://www.tenable.com/plugins/nessus/124029
- https://www.itpro.com/security/exploitation-of-docker-remote-api-servers-has-reached-a-critical-level
- https://blackhat.com/docs/us-17/thursday/us-17-Cherny-Well-That-Escalated-Quickly-How-Abusing-The-Docker-API-Led-To-Remote-Code-Execution-Same-Origin-Bypass-And-Persistence_wp.pdf
