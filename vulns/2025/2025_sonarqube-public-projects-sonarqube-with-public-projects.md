---
title: 'sonarqube-public-projects: Sonarqube with public projects'
cve: ''
severity: 低危
type: ''
vendor: ''
product: sonarqube public projects
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/sonarqube-public-projects.yaml
biupoc_url: https://poc.biu.life/ti/Kt0wwgAIcceHAwNizGkXKaMgLaHZqDbY4v0tXlrI6QFXt7V0ryY_w5vC10NQ1n4zucBHxbqTIwZ1Mfl7ytsetQ
references:
- https://www.tenable.com/plugins/was/114468
- https://github.com/Elsfa7-110/kenzer-templates/blob/main/nuclei/vulnscan/low/sonarqube-public-projects.yaml
- https://community.sonarsource.com/t/public-project-access-in-self-hosted-sonarqube-compared-to-sonarcloud/139219
- https://docs.sonarsource.com/sonarqube-server/project-administration/setting-project-permissions/
- https://sonarcloud.io/explore/projects
- https://next.sonarqube.com/sonarqube/projects
- https://github.com/SonarSource/sonarcloud_examples
- https://www.tenable.com/plugins/was/families/Data%20Exposure
---

# sonarqube-public-projects: Sonarqube with public projects

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Kt0wwgAIcceHAwNizGkXKaMgLaHZqDbY4v0tXlrI6QFXt7V0ryY_w5vC10NQ1n4zucBHxbqTIwZ1Mfl7ytsetQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：sonarqube public projects
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Sonarqube public projects detected.

## PoC

```yaml
id: sonarqube-public-projects

info:
  name: Sonarqube with public projects
  author: sickwell
  severity: low
  description: Sonarqube public projects detected.
  reference:
    - https://next.sonarqube.com/sonarqube/web_api/api/components/suggestions?internal=true
  metadata:
    max-request: 1
  tags: sonarqube,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/api/components/suggestions?recentlyBrowsed="

    matchers-condition: and
    matchers:
      - type: status
        status:
          - 200

      - type: word
        words:
          - '"results":'
          - '"items":'
          - '"more":'
        part: body
        condition: and
# digest: 4a0a00473045022030bf27dfb211b9b7f40ff7ef489ac5c27d0768551935983501644ebffd3a0034022100e2473d3efb107aab545e10b246827a2a12049073ec84bd814e8b7c4f6ce4617f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_sonarqube-public-projects-sonarqube-with-public-projects.yaml`](../../pocs/2025/2025_sonarqube-public-projects-sonarqube-with-public-projects.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/sonarqube-public-projects.yaml
- https://www.tenable.com/plugins/was/114468
- https://github.com/Elsfa7-110/kenzer-templates/blob/main/nuclei/vulnscan/low/sonarqube-public-projects.yaml
- https://community.sonarsource.com/t/public-project-access-in-self-hosted-sonarqube-compared-to-sonarcloud/139219
- https://docs.sonarsource.com/sonarqube-server/project-administration/setting-project-permissions/
- https://sonarcloud.io/explore/projects
- https://next.sonarqube.com/sonarqube/projects
- https://github.com/SonarSource/sonarcloud_examples
- https://www.tenable.com/plugins/was/families/Data%20Exposure
