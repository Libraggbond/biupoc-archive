---
title: 'gitlab-ci-yml: GitLab CI YAML - Exposure'
cve: ''
severity: 中危
type: ''
vendor: gitlab
product: GitLab CI YAML
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/gitlab-ci-yml.yaml
biupoc_url: https://poc.biu.life/ti/7OpiwqNi_g_fGicFyAqhYu8c_ZGJF3lPhJUuqKKpQE5f3uJUm_FC6It2JoftIc_2FP3Fsyu7R_JJOh9u66ZRUw
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/gitlab-ci-yml.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.3
---

# gitlab-ci-yml: GitLab CI YAML - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7OpiwqNi_g_fGicFyAqhYu8c_ZGJF3lPhJUuqKKpQE5f3uJUm_FC6It2JoftIc_2FP3Fsyu7R_JJOh9u66ZRUw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：GitLab CI YAML
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The gitlab-ci.yml file, used for configuring CI/CD pipelines in GitLab, has been found exposed. This file contains crucial details about the build, test, and deployment processes, and may include sensitive information such as API keys, tokens, environment variables, and other credentials.

## PoC

```yaml
id: gitlab-ci-yml

info:
  name: GitLab CI YAML - Exposure
  author: DhiyaneshDK
  severity: medium
  description: |
    The gitlab-ci.yml file, used for configuring CI/CD pipelines in GitLab, has been found exposed. This file contains crucial details about the build, test, and deployment processes, and may include sensitive information such as API keys, tokens, environment variables, and other credentials.
  impact: |
    Unauthorized access to this file can lead to severe security risks and operational disruptions.
  reference:
    - https://x.com/RootMoksha/status/1816571625388818923/photo/1
  classification:
    cpe: cpe:2.3:a:gitlab:gitlab:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 2
    vendor: gitlab
    product: gitlab
    shodan-query: html:"gitlab-ci.yml"
  tags: exposure,config,cicd,gitlab,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.gitlab-ci.yml"
      - "{{BaseURL}}/gitlab-ci.yml"
      - "{{BaseURL}}/.gitlab-ci/variables.yml"

    stop-at-first-match: true

    matchers-condition: or
    matchers:
      - type: word
        part: body
        words:
          - "variables:"
          - "before_script:"
        condition: and

      - type: word
        part: body
        words:
          - "stage: build"
          - "script:"
          - "image:"
        condition: and

      - type: word
        part: body
        words:
          - "variables:"
          - "releasePath:"
          - "sshUser:"
        condition: and
# digest: 4a0a00473045022100c877bd4fb88365607b2966eb9742a2aac22dff1a851dab47090c4c7c31be4edd02207d445bfa36816c2fb91dd975b72cf9cf14d5887a5ee20576b14c0604cb3d0f1c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gitlab-ci-yml-gitlab-ci-yaml-exposure.yaml`](../../pocs/2025/2025_gitlab-ci-yml-gitlab-ci-yaml-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/gitlab-ci-yml.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.3
