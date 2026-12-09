---
title: 'file-disable-nginx-server-tokens: Disbale Nginx Server Tokens'
cve: ''
severity: 中危
type: ''
vendor: f5
product: nginx
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/nginx/file-disable-nginx-server-tokens.yaml
biupoc_url: https://poc.biu.life/ti/xnX_Ld6TcUYxW9uozRpz4HQaqLFfEZlHLOhg8XPS8x8ZW51yKn6P3VhTq7iifivtGhHw-rmL8lovsUez4AaJu09F5IU5B1S_QQOu
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.7
- https://github.com/projectdiscovery/nuclei-templates/blob/main/file/fingerprints/file-disable-nginx-server-tokens.yaml
- https://nginx.org/en/docs/http/ngx_http_core_module.html#server_tokens
- https://stackoverflow.com/questions/20247184/nginx-server-tokens-off-does-not-remove-the-server-header
- https://serverfault.com/questions/901224/how-to-disable-server-and-server-tokens-header-parameters-on-nginx
- https://www.tecmint.com/hide-nginx-server-version-in-linux/
- https://github.com/projectdiscovery/nuclei-templates
---

# file-disable-nginx-server-tokens: Disbale Nginx Server Tokens

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xnX_Ld6TcUYxW9uozRpz4HQaqLFfEZlHLOhg8XPS8x8ZW51yKn6P3VhTq7iifivtGhHw-rmL8lovsUez4AaJu09F5IU5B1S_QQOu) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：nginx
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects if 'server_tokens' is enabled in Nginx, which can reveal version information.

## PoC

```yaml
id: file-disable-nginx-server-tokens

info:
  name: Disbale Nginx Server Tokens
  author: pussycat0x
  severity: medium
  description: |
    Detects if 'server_tokens' is enabled in Nginx, which can reveal version information.
  remediation: |
    Set 'server_tokens off;' in /etc/nginx/nginx.conf and restart Nginx.
  reference:
    - https://wiki.devsecopsguides.com/docs/checklists/nginx/
    - https://nginx.org/en/docs/http/ngx_http_core_module.html#server_tokens
  metadata:
    verified: true
  tags: audit,nginx,file,hardening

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
          - "server_tokens off"
        negative: true
# digest: 490a00463044022005eda67c173c569f2d97872d747f9fcd6306c7446801185ca64f9334d7a6409902207e28392503724069888c324f62d433decdcc87d098edc53af34a246b5e2261a0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_file-disable-nginx-server-tokens-disbale-nginx-server-tokens.yaml`](../../pocs/2025/2025_file-disable-nginx-server-tokens-disbale-nginx-server-tokens.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/nginx/file-disable-nginx-server-tokens.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.7
- https://github.com/projectdiscovery/nuclei-templates/blob/main/file/fingerprints/file-disable-nginx-server-tokens.yaml
- https://nginx.org/en/docs/http/ngx_http_core_module.html#server_tokens
- https://stackoverflow.com/questions/20247184/nginx-server-tokens-off-does-not-remove-the-server-header
- https://serverfault.com/questions/901224/how-to-disable-server-and-server-tokens-header-parameters-on-nginx
- https://www.tecmint.com/hide-nginx-server-version-in-linux/
- https://github.com/projectdiscovery/nuclei-templates
