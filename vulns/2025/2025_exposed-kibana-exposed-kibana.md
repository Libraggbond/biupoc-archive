---
title: 'exposed-kibana: Exposed Kibana'
cve: ''
severity: 中危
type: ''
vendor: elastic
product: Kibana
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/exposed-kibana.yaml
biupoc_url: https://poc.biu.life/ti/pd0xBm62e3xBza39eglztrRwPvK8pQ5dtkc2FcNMMI1zSNSdBcUNPzEdQd1GwQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/exposed-kibana.yaml
- https://pentest-tools.com/vulnerabilities-exploits/exposed-kibana_25210
- https://infosecwriteups.com/unauthenticated-kibana-dashboard-access-a-serious-security-risk-you-cant-ignore-002d4d0e24b9
- https://9oelm.github.io/2022-01-02--elasticpwn-how-to-find-and-collect-data-from-exposed-elasticsearch-and-kibana-instances/
- https://thehackernews.com/2019/04/kibana-data-security.html
- https://securityaffairs.com/83215/breaking-news/exposed-kibana-installs.html
- https://medium.com/@InfoSecIta/kibana-the-new-toy-for-pentesters-bughunters-hackers-e72048bd98b0
- https://binsec.nl/bug-bounty-unauthenticated-kibana-log-server/
---

# exposed-kibana: Exposed Kibana

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pd0xBm62e3xBza39eglztrRwPvK8pQ5dtkc2FcNMMI1zSNSdBcUNPzEdQd1GwQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Kibana
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Kibana is exposed.

## PoC

```yaml
id: exposed-kibana

info:
  name: Exposed Kibana
  author: Shine
  severity: medium
  description: Kibana is exposed.
  metadata:
    max-request: 3
  tags: kibana,unauth,misconfig,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'
      - '{{BaseURL}}/app/kibana'
      - '{{BaseURL}}/app/kibana/'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'kibanaWelcomeView'
          - 'kibanaWelcomeLogo'
          - 'kibanaWelcomeTitle'

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100ca1bfeb861031d5668b3230180b95b94850970b41f04664245b538a7e0aebdcc02207b4e2bbd772c2e2396a107d3bb93185ee9f482da6428e59972da34857189bb25:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_exposed-kibana-exposed-kibana.yaml`](../../pocs/2025/2025_exposed-kibana-exposed-kibana.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/exposed-kibana.yaml
- https://pentest-tools.com/vulnerabilities-exploits/exposed-kibana_25210
- https://infosecwriteups.com/unauthenticated-kibana-dashboard-access-a-serious-security-risk-you-cant-ignore-002d4d0e24b9
- https://9oelm.github.io/2022-01-02--elasticpwn-how-to-find-and-collect-data-from-exposed-elasticsearch-and-kibana-instances/
- https://thehackernews.com/2019/04/kibana-data-security.html
- https://securityaffairs.com/83215/breaking-news/exposed-kibana-installs.html
- https://medium.com/@InfoSecIta/kibana-the-new-toy-for-pentesters-bughunters-hackers-e72048bd98b0
- https://binsec.nl/bug-bounty-unauthenticated-kibana-log-server/
