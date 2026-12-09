---
title: 'file-missing-nginx-hsts: Missing Nginx HSTS'
cve: ''
severity: 高危
type: ''
vendor: f5
product: nginx
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/nginx/file-nginx-hsts-missing.yaml
biupoc_url: https://poc.biu.life/ti/jQjVDk1CIy0byEEWm5a2LL9JTEAshdfl5PKlE8sG-qWxwCoHaXf0bj0zjGNcsfffunnU1Xqsp6OZWlay
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.7
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/projectdiscovery/nuclei-templates
- https://serverfault.com/questions/874936/adding-hsts-to-nginx-config
- https://blog.nginx.org/blog/http-strict-transport-security-hsts-and-nginx
- https://github.com/NginxProxyManager/nginx-proxy-manager/discussions/5464
- https://stackoverflow.com/questions/56015810/nginx-error-page-404-hsts-header-missing
- https://forum.directadmin.com/threads/hostname-hsts-header-is-missing-when-using-nginx-or-nginx_apache.64749/
- https://gixy.getpagespeed.com/checks/hsts-header/
- https://kinsta.com/blog/hsts-missing-from-https-server/
---

# file-missing-nginx-hsts: Missing Nginx HSTS

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jQjVDk1CIy0byEEWm5a2LL9JTEAshdfl5PKlE8sG-qWxwCoHaXf0bj0zjGNcsfffunnU1Xqsp6OZWlay) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：nginx
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensures that HSTS (Strict-Transport-Security) is enabled in Nginx.

## PoC

```yaml
id: file-missing-nginx-hsts

info:
  name: Missing Nginx HSTS
  author: pussycat0x
  severity: high
  description: |
    Ensures that HSTS (Strict-Transport-Security) is enabled in Nginx.
  remediation: |
    Add 'add_header Strict-Transport-Security "max-age=31536000; includeSubDomains; preload";' in /etc/nginx/nginx.conf under the server block.
  reference:
    - https://wiki.devsecopsguides.com/docs/checklists/nginx/
    - https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Strict-Transport-Security
  metadata:
    verified: true
  tags: file,audit,nginx,hardening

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
          - 'add_header Strict-Transport-Security '
        negative: true
# digest: 490a00463044022068d501fe41912d1e66beaffb5bf0a26772b8a5739d8f8ebe02c4e9f8f78011e902206171c0708c46e26b21e227e2d385d63366cb7f2bba81b7f59217a02903b48428:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_file-missing-nginx-hsts-missing-nginx-hsts.yaml`](../../pocs/2025/2025_file-missing-nginx-hsts-missing-nginx-hsts.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/nginx/file-nginx-hsts-missing.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.7
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/projectdiscovery/nuclei-templates
- https://serverfault.com/questions/874936/adding-hsts-to-nginx-config
- https://blog.nginx.org/blog/http-strict-transport-security-hsts-and-nginx
- https://github.com/NginxProxyManager/nginx-proxy-manager/discussions/5464
- https://stackoverflow.com/questions/56015810/nginx-error-page-404-hsts-header-missing
- https://forum.directadmin.com/threads/hostname-hsts-header-is-missing-when-using-nginx-or-nginx_apache.64749/
- https://gixy.getpagespeed.com/checks/hsts-header/
- https://kinsta.com/blog/hsts-missing-from-https-server/
