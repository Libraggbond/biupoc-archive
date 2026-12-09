---
title: 'consul-rexec-rce: Consul rexec RCE'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Consul rexec
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/consul-rexec-rce.yaml
biupoc_url: https://poc.biu.life/ti/h--oT6MC6By9cqyt3GIoJhpUgnwDSgyQm43GrP28gm1rMwEHpS7w1FRfGsMDhTlVdbSi
references:
- https://www.exploit-db.com/exploits/46073
- https://www.rapid7.com/db/modules/exploit/multi/misc/consul_rexec_exec/
- https://github.com/owalid/consul-rce
- https://www.hahwul.com/blog/2019/hashicorp-consul-rce-via-rexec/
- https://www.infosecmatter.com/metasploit-module-library/?mm=exploit/multi/misc/consul_rexec_exec
- https://github.com/emadshanab/goby-poc/blob/main/Consul_Rexec_RCE.json
- https://www.hashicorp.com/en/blog/protecting-consul-from-rce-risk-in-specific-configurations
- https://www.exploit-db.com/exploits/51117
- https://security.snyk.io/vuln/SNYK-GOLANG-GITHUBCOMHASHICORPCONSULAGENT-559114
- https://www.kernelpicnic.net/2017/05/29/Pivoting-from-blind-SSRF-to-RCE-with-Hashicorp-Consul.html
---

# consul-rexec-rce: Consul rexec RCE

> 数据来源：[BiuPoC](https://poc.biu.life/ti/h--oT6MC6By9cqyt3GIoJhpUgnwDSgyQm43GrP28gm1rMwEHpS7w1FRfGsMDhTlVdbSi) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Consul rexec
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Consul rexec RCE

## PoC

```yaml
id: consul-rexec-rce

info:
  name: Consul rexec RCE
  author: imlonghao
  severity: high
  verified: false
  description: |-
    Consul rexec RCE
  tags: consul,rexec,rce
  created: 2024/04/04

rules:
  r0:
    request:
      method: GET
      path: /v1/agent/self
    expression: 'response.status == 200 && response.content_type.contains("json") && response.body.bcontains(b"\"DisableRemoteExec\": false")'
expression: r0()
```

独立文件：[`pocs/2025/2025_consul-rexec-rce-consul-rexec-rce.yaml`](../../pocs/2025/2025_consul-rexec-rce-consul-rexec-rce.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/consul-rexec-rce.yaml
- https://www.exploit-db.com/exploits/46073
- https://www.rapid7.com/db/modules/exploit/multi/misc/consul_rexec_exec/
- https://github.com/owalid/consul-rce
- https://www.hahwul.com/blog/2019/hashicorp-consul-rce-via-rexec/
- https://www.infosecmatter.com/metasploit-module-library/?mm=exploit/multi/misc/consul_rexec_exec
- https://github.com/emadshanab/goby-poc/blob/main/Consul_Rexec_RCE.json
- https://www.hashicorp.com/en/blog/protecting-consul-from-rce-risk-in-specific-configurations
- https://www.exploit-db.com/exploits/51117
- https://security.snyk.io/vuln/SNYK-GOLANG-GITHUBCOMHASHICORPCONSULAGENT-559114
- https://www.kernelpicnic.net/2017/05/29/Pivoting-from-blind-SSRF-to-RCE-with-Hashicorp-Consul.html
