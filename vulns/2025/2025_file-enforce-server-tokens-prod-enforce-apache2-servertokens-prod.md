---
title: 'file-enforce-server-tokens-prod: Enforce Apache2 ServerTokens Prod'
cve: ''
severity: 中危
type: ''
vendor: ''
product: file enforce server tokens prod
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/apache/file-enforce-server-tokens-prod.yaml
biupoc_url: https://poc.biu.life/ti/sYa67J80h5Gm0AlBybhM_DQfjhtBZ9XSLMeQSLERhbEPn9Tf8J30L5ChTM51xRwFxwzhbi0qEDQFoXK8K06YegxOFpSumEAAObfG3CqkdQ
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.7
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/projectdiscovery/nuclei-templates
- https://httpd.apache.org/docs/2.4/server-wide.html
- https://askubuntu.com/questions/184365/setting-servertokens-and-serversignature-in-apache
- https://serverfault.com/questions/399421/linux-apache-2-2-6-servertokens-full-change-to-servertokens-prod
- https://parth-raj.medium.com/apache-server-series-part-4-apache-hardening-secure-your-web-server-e7c2f0386c14
---

# file-enforce-server-tokens-prod: Enforce Apache2 ServerTokens Prod

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sYa67J80h5Gm0AlBybhM_DQfjhtBZ9XSLMeQSLERhbEPn9Tf8J30L5ChTM51xRwFxwzhbi0qEDQFoXK8K06YegxOFpSumEAAObfG3CqkdQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：file enforce server tokens prod
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

ServerTokens should be set to 'Prod' to prevent Apache from exposing version details in response headers.

## PoC

```yaml
id: file-enforce-server-tokens-prod

info:
  name: Enforce Apache2 ServerTokens Prod
  author: pussycat0x
  severity: medium
  description: |
    ServerTokens should be set to 'Prod' to prevent Apache from exposing version details in response headers.
  remediation: |
    Set 'ServerTokens Prod' in the Apache configuration file and restart the service.
  reference:
    - https://httpd.apache.org/docs/2.4/mod/core.html#servertokens
  metadata:
    verified: true
  tags: audit,config,file,apache,hardening

file:
  - extensions:
      - conf

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "<Directory"
          - "<FilesMatch"
        condition: and

      - type: word
        words:
          - "ServerTokens Prod"
        negative: true
# digest: 4a0a0047304502203e2c006ed53c2e090511e51e530a99cc72cf7fbcaba4c13b3075e2ded3bd4e81022100b2daccea27a12d56eb104781903fadfb001e031c5c7aee4b9f6e06233b12f75c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_file-enforce-server-tokens-prod-enforce-apache2-servertokens-prod.yaml`](../../pocs/2025/2025_file-enforce-server-tokens-prod-enforce-apache2-servertokens-prod.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/apache/file-enforce-server-tokens-prod.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.7
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/projectdiscovery/nuclei-templates
- https://httpd.apache.org/docs/2.4/server-wide.html
- https://askubuntu.com/questions/184365/setting-servertokens-and-serversignature-in-apache
- https://serverfault.com/questions/399421/linux-apache-2-2-6-servertokens-full-change-to-servertokens-prod
- https://parth-raj.medium.com/apache-server-series-part-4-apache-hardening-secure-your-web-server-e7c2f0386c14
