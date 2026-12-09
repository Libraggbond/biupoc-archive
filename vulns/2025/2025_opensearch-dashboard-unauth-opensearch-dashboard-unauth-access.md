---
title: 'opensearch-dashboard-unauth: OpenSearch Dashboard - Unauth Access'
cve: ''
severity: 高危
type: ''
vendor: ''
product: OpenSearch Dashboard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/opensearch-dashboard-unauth.yaml
biupoc_url: https://poc.biu.life/ti/Vdm7CziKhyDKxpyiCeAoLoSn1qbWCsxbAgYjbZ8CIqBbHBYCnI64ea7K5WkTKSGhptxZoQsY5pkD0X4Wm77HN65S741DjmBVOagr
references:
- https://pentest-tools.com/vulnerabilities-exploits/opensearch-dashboard-unauth-access_27294
- https://docs.opensearch.org/latest/security/access-control/anonymous-authentication/
- https://forum.opensearch.org/t/display-dashboard-for-unauthenticated-users/24544
- https://forum.opensearch.org/t/anonymous-dashboard-access/18876
- https://repost.aws/knowledge-center/anonymous-not-authorized-opensearch
- https://forum.opensearch.org/t/need-help-in-setting-up-anonymous-auth-for-opensearch-and-opensearch-dashboards/11606
- https://docs.aws.amazon.com/opensearch-service/latest/developerguide/fgac.html
---

# opensearch-dashboard-unauth: OpenSearch Dashboard - Unauth Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Vdm7CziKhyDKxpyiCeAoLoSn1qbWCsxbAgYjbZ8CIqBbHBYCnI64ea7K5WkTKSGhptxZoQsY5pkD0X4Wm77HN65S741DjmBVOagr) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：OpenSearch Dashboard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

OpenSearch Dashboard is a visualization and management tool for OpenSearch. This template detects instances that are accessible without authentication, potentially exposing sensitive data and system information.

## PoC

```yaml
id: opensearch-dashboard-unauth

info:
  name: OpenSearch Dashboard - Unauth Access
  author: ritikchaddha
  severity: high
  description: |
    OpenSearch Dashboard is a visualization and management tool for OpenSearch. This template detects instances that are accessible without authentication, potentially exposing sensitive data and system information.
  reference:
    - https://opensearch.org/docs/latest/dashboards/index/
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"OpenSearch"
    fofa-query: title="OpenSearch"
  tags: opensearch,dashboard,misconfig,unauth,vuln

http:
  - raw:
      - |
        GET /app/home#/ HTTP/1.1
        Host: {{Hostname}}

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "/ui/fonts/source_sans_3/SourceSans3"
          - "font-family: 'Source Code Pro"
          - "OpenSearch"
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100e5d06b489495400964a04adc00273a09ffeed9f51e8e9c2bd76ac821cead213b022100a22088661151d2c6ad9d7fabd4bb3f13d70e19a641cf4fb5151b91978a334f10:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_opensearch-dashboard-unauth-opensearch-dashboard-unauth-access.yaml`](../../pocs/2025/2025_opensearch-dashboard-unauth-opensearch-dashboard-unauth-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/opensearch-dashboard-unauth.yaml
- https://pentest-tools.com/vulnerabilities-exploits/opensearch-dashboard-unauth-access_27294
- https://docs.opensearch.org/latest/security/access-control/anonymous-authentication/
- https://forum.opensearch.org/t/display-dashboard-for-unauthenticated-users/24544
- https://forum.opensearch.org/t/anonymous-dashboard-access/18876
- https://repost.aws/knowledge-center/anonymous-not-authorized-opensearch
- https://forum.opensearch.org/t/need-help-in-setting-up-anonymous-auth-for-opensearch-and-opensearch-dashboards/11606
- https://docs.aws.amazon.com/opensearch-service/latest/developerguide/fgac.html
