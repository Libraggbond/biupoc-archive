---
title: 'docker-cloud: Docker Cloud Yaml - File Disclosure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Docker Cloud
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/docker-cloud.yaml
biupoc_url: https://poc.biu.life/ti/YdwOxkkS6rfnhqzgho7pQ_Qdlq6xFNnxT9iNwEEJZ9n50ca09SabwF6ub__9fbz-ILu4e3H04XyuM8s7tNAi5yoU
references:
- https://pentest-tools.com/vulnerabilities-exploits/docker-cloud-yaml-file-disclosure_25836
---

# docker-cloud: Docker Cloud Yaml - File Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YdwOxkkS6rfnhqzgho7pQ_Qdlq6xFNnxT9iNwEEJZ9n50ca09SabwF6ub__9fbz-ILu4e3H04XyuM8s7tNAi5yoU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Docker Cloud
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Docker cloud internal yaml file is exposed.

## PoC

```yaml
id: docker-cloud

info:
  name: Docker Cloud Yaml - File Disclosure
  author: DhiyaneshDK
  severity: medium
  description: Docker cloud internal yaml file is exposed.
  reference:
    - https://www.exploit-db.com/ghdb/7959
  metadata:
    verified: true
    max-request: 1
    google-query: intitle:"index of" "docker-cloud.yml"
  tags: exposure,cloud,devops,docker,files,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/docker-cloud.yml"

    matchers-condition: and
    matchers:
      - type: regex
        regex:
          - '(?m)^  image:'
          - '(?m)^  ports:'
        condition: and

      - type: word
        part: header
        words:
          - "application/json"
          - "text/html"
        negative: true
        condition: or

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100d9f72cba2e08a2db1cd2809086de9bcb21559f9199f97868db5704c6ad342bd80220066ef1aa815b3dd79fa7ac88b54c3587696c7b8b2e06845e7d1e5590bfabb930:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_docker-cloud-docker-cloud-yaml-file-disclosure.yaml`](../../pocs/2025/2025_docker-cloud-docker-cloud-yaml-file-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/docker-cloud.yaml
- https://pentest-tools.com/vulnerabilities-exploits/docker-cloud-yaml-file-disclosure_25836
