---
title: 'label-studio-signup: Label Studio - Sign-up Detect'
cve: ''
severity: ''
type: ''
vendor: heartex
product: Label Studio
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/label-studio-signup.yaml
biupoc_url: https://poc.biu.life/ti/Q2D6L_KUJbrPVeyUP0uVKyPzpQaJe9NuNXdJgLwIiYoiNtpHomTzjS-oo9WDNYyHMbZmMwDMQAgzxw9Nq78mUBC9Qw
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.1
- https://labelstud.io/guide/signup
- https://labelstud.io/quick-start/
- https://labelstud.io/
- https://label-studio-annotate.azurewebsites.net/user/signup
- https://github.com/projectdiscovery/nuclei-templates
- https://labelstud.io/guide/signup.html
- https://support.humansignal.com/hc/en-us/articles/27977559974029-How-to-handle-issues-with-reset-password-links
---

# label-studio-signup: Label Studio - Sign-up Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Q2D6L_KUJbrPVeyUP0uVKyPzpQaJe9NuNXdJgLwIiYoiNtpHomTzjS-oo9WDNYyHMbZmMwDMQAgzxw9Nq78mUBC9Qw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：Label Studio
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects the presence of the Label Studio sign-up.

## PoC

```yaml
id: label-studio-signup

info:
  name: Label Studio - Sign-up Detect
  author: DhiyaneshDK
  severity: unknown
  description: |
    Detects the presence of the Label Studio sign-up.
  classification:
    cpe: cpe:2.3:a:heartex:label_studio:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: heartex
    product: label_studio
    shodan-query: http.favicon.hash:-1649949475
  tags: label-studio,sign-up,misconfig,vuln

http:
  - raw:
      - |
        GET /user/signup HTTP/1.1
        Host: {{Hostname}}
        Accept: */*

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Label Studio"
          - "Sign up"
          - "Create Account"
        condition: and

      - type: status
        status:
          - 200
# digest: 490a0046304402204c160aff097f53f9807e26965556c09f654e23441c2974a6b60267fa81cae08b022022ee56625af7b4c4e2dfc29690c2bbb9c3989f681ba1b399a60f37b5c2aab08d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_label-studio-signup-label-studio-sign-up-detect.yaml`](../../pocs/2025/2025_label-studio-signup-label-studio-sign-up-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/label-studio-signup.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.1
- https://labelstud.io/guide/signup
- https://labelstud.io/quick-start/
- https://labelstud.io/
- https://label-studio-annotate.azurewebsites.net/user/signup
- https://github.com/projectdiscovery/nuclei-templates
- https://labelstud.io/guide/signup.html
- https://support.humansignal.com/hc/en-us/articles/27977559974029-How-to-handle-issues-with-reset-password-links
