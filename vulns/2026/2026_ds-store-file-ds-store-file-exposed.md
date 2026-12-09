---
title: 'ds-store-file: DS_Store File - Exposed'
cve: ''
severity: 低危
type: ''
vendor: ''
product: DS_Store File
published: '2026-08-18'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/ds-store-file.yaml
biupoc_url: https://poc.biu.life/ti/NilaTB7z1ECwquibN_GkFZhKMcgNU7IcpTMy_1Pfa9NvCgWgKgky-rcOcj-w892n0kUxUheSq6EjNQ
references:
- https://github.com/lijiejie/ds_store_exp
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/ds-store-file.yaml
- https://s4e.io/tools/ds-store-file-config-exposure-scanner
- https://starlog.is/articles/cybersecurity/lijiejie-ds-store-exp
- https://www.seanmackert.com/blog/directory-and-file-discovery-with-ds_store/
- https://en.wikipedia.org/wiki/.DS_Store
- https://cybernews.com/security/microsoft-vancouver-leaking-website-credentials-via-overlooked-ds-store-file/
- https://www.techradar.com/news/leftover-files-are-putting-visitors-to-popular-websites-at-risk
- https://eclecticlight.co/2025/11/15/explainer-ds_store-files-2/
---

# ds-store-file: DS_Store File - Exposed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NilaTB7z1ECwquibN_GkFZhKMcgNU7IcpTMy_1Pfa9NvCgWgKgky-rcOcj-w892n0kUxUheSq6EjNQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：DS_Store File
- **收录日期**：2026-08-18
- **PoC 状态**：Public

## 描述

A .DS_Store file was found. This file may contain names of files that exist on the server, including backups or other files that aren't meant to be publicly available.

## PoC

```yaml
id: ds-store-file

info:
  name: DS_Store File - Exposed
  author: 0w4ys,pwnhxl
  severity: low
  description: A .DS_Store file was found. This file may contain names of files that exist on the server, including backups or other files that aren't meant to be publicly available.
  reference:
    - https://github.com/lijiejie/ds_store_exp
  metadata:
    max-request: 1
  tags: exposure,files,ds_store,config,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.DS_Store"

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - "contains(hex_encode(body), '44534442')"
          - "contains(hex_encode(body), '0000000142756431')"
        condition: or

      - type: dsl
        negative: true
        dsl:
          - "contains(to_lower(body), '\0<\0h\0t\0m\0l')"
          - "contains(to_lower(body), '\0<\0b\0o\0d\0y')"

      - type: dsl
        dsl:
          - 'status_code == 200'

      - type: dsl
        dsl:
          - 'contains(to_lower(header), "accept-ranges: bytes")'
          - 'contains(to_lower(header), "octet-stream")'
        condition: or
# digest: 490a00463044022000d2cb917ba5f28abce9cc549e89ed18151914a6f61b35ebb39dcb572eb582ab02206005c5adbf6740c7314f4325e6e87561a4a3724d3515c634f5866de8625a8022:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_ds-store-file-ds-store-file-exposed.yaml`](../../pocs/2026/2026_ds-store-file-ds-store-file-exposed.yaml)


## 参考链接

- https://github.com/lijiejie/ds_store_exp
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/ds-store-file.yaml
- https://s4e.io/tools/ds-store-file-config-exposure-scanner
- https://starlog.is/articles/cybersecurity/lijiejie-ds-store-exp
- https://www.seanmackert.com/blog/directory-and-file-discovery-with-ds_store/
- https://en.wikipedia.org/wiki/.DS_Store
- https://cybernews.com/security/microsoft-vancouver-leaking-website-credentials-via-overlooked-ds-store-file/
- https://www.techradar.com/news/leftover-files-are-putting-visitors-to-popular-websites-at-risk
- https://eclecticlight.co/2025/11/15/explainer-ds_store-files-2/
