---
title: 'file-missing-nginx-rate-limiting: Missing Nginx Rate Limiting Configuration'
cve: ''
severity: 中危
type: ''
vendor: f5
product: Nginx
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/nginx/file-nginx-rate-limiting.yaml
biupoc_url: https://poc.biu.life/ti/_wtH_9-t3SYby9fksVP7cKSlYh7WS82Xhk_UsfjcMrtDQwhwVvnfnHjrQvX5s3MIhuEfypdNMkvF1m9_Km-wi-0GlgcbGJWD2yaAjuttQKl4GVTL
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.7
- https://github.com/projectdiscovery/nuclei-templates
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/OWASP/nest/issues/3905
- https://blog.nginx.org/blog/rate-limiting-nginx
- https://docs.nginx.com/nginx/admin-guide/security-controls/controlling-access-proxied-http/
---

# file-missing-nginx-rate-limiting: Missing Nginx Rate Limiting Configuration

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_wtH_9-t3SYby9fksVP7cKSlYh7WS82Xhk_UsfjcMrtDQwhwVvnfnHjrQvX5s3MIhuEfypdNMkvF1m9_Km-wi-0GlgcbGJWD2yaAjuttQKl4GVTL) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Nginx
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensures that rate limiting is properly configured in Nginx to prevent excessive requests from a single client.

## PoC

```yaml
id: file-missing-nginx-rate-limiting

info:
  name: Missing Nginx Rate Limiting Configuration
  author: pussycat0x
  severity: medium
  description: |
    Ensures that rate limiting is properly configured in Nginx to prevent excessive requests from a single client.
  remediation: |
    Add 'limit_req_zone $binary_remote_addr zone=mylimit:10m rate=10r/s;' in /etc/nginx/nginx.conf.
  reference:
    - https://wiki.devsecopsguides.com/docs/checklists/mongodb/
    - https://nginx.org/en/docs/http/ngx_http_limit_req_module.html
  metadata:
    verified: true
  tags: audit,file,nginx,hardening

file:
  - extensions:
      - conf

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "http"
          - "events"
        condition: and

      - type: word
        words:
          - "limit_req_zone $binary_remote_addr zone="
          - "rate="
        condition: and
        negative: true
# digest: 4a0a00473045022100876d7bd496d8aafd74b3cc2879968f46d1dab56f86072bcee7a3d3fc4619579d022030b12c854fafb64fb3041a91ead557252c322011a37e9f602cf11b177078eb39:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_file-missing-nginx-rate-limiting-missing-nginx-rate-limiting-configuration.yaml`](../../pocs/2025/2025_file-missing-nginx-rate-limiting-missing-nginx-rate-limiting-configuration.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/nginx/file-nginx-rate-limiting.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.7
- https://github.com/projectdiscovery/nuclei-templates
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/OWASP/nest/issues/3905
- https://blog.nginx.org/blog/rate-limiting-nginx
- https://docs.nginx.com/nginx/admin-guide/security-controls/controlling-access-proxied-http/
