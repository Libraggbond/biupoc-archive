---
title: 'justboil-me-image-upload: JustBoil.me Images Plugin - Exposed Image Upload'
cve: ''
severity: 中危
type: ''
vendor: ''
product: justboil-me-image-upload
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/justboil-me-image-upload.yaml
biupoc_url: https://poc.biu.life/ti/2T8OKRetAQLTjyB79KFZctgjuPCdb4PB_0cf4KEfTBY67RzID0nvPYN5ZY8EtpWyefSqrmcNHwySOp-tcDWecYZ5lewNl5_EsbQ1b-LZ2AtpIK7MKiM
references:
- https://github.com/vikdiesel/justboil.me
- https://s4e.io/tools/justboilme-images-plugin-exposed-image-upload-scanner
- https://forum.pkp.sfu.ca/t/tiny-mce-justboil-me-vulnerability/60534
- https://justboil.marketto.ru/
- https://cxsecurity.com/issue/WLB-2019020176
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/vulnerabilities/other/justboil-me-image-upload.yaml
- https://cxsecurity.com/issue/WLB-2019050108
- https://github.com/projectdiscovery/nuclei-templates/issues/12741
- https://forum.pkp.sfu.ca/t/justboil-me-image-upload-error/33738
- https://github.com/justboil
---

# justboil-me-image-upload: JustBoil.me Images Plugin - Exposed Image Upload

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2T8OKRetAQLTjyB79KFZctgjuPCdb4PB_0cf4KEfTBY67RzID0nvPYN5ZY8EtpWyefSqrmcNHwySOp-tcDWecYZ5lewNl5_EsbQ1b-LZ2AtpIK7MKiM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：justboil-me-image-upload
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

JustBoil.me Images Plugin for TinyMCE contains an exposed dialog interface that could lead to potential security vulnerabilities. The plugin's dialog-v4.htm file is accessible without proper access controls, which may allow unauthorized access to image upload functionality.

## PoC

```yaml
id: justboil-me-image-upload

info:
  name: JustBoil.me Images Plugin - Exposed Image Upload
  author: 0xr2r
  severity: medium
  description: |
    JustBoil.me Images Plugin for TinyMCE contains an exposed dialog interface that could lead to potential security vulnerabilities. The plugin's dialog-v4.htm file is accessible without proper access controls, which may allow unauthorized access to image upload functionality.
  reference:
    - https://cxsecurity.com/issue/WLB-2019050108
  metadata:
    verified: true
    max-request: 1
    fofa-query: body="/plugins/generic/tinymce/plugins/justboil.me/"
    shodan-query: inurl:"/plugins/generic/tinymce/plugins/justboil.me/"
  tags: justboil,tinymce,plugin,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/plugins/generic/tinymce/plugins/justboil.me/dialog-v4.htm"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "JustBoil.me Images Plugin"
          - "TinyMCE"
          - "upload_infobar"
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100b5096049ecf0d84742385bb4a625c76dbd9c41b9dc4e5bbb0320d837720906b40221009b8c729f582e702062ca977534856ce98f55d9f2543dc656b3fe82feb985ee4c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_justboil-me-image-upload-justboil-me-images-plugin-exposed-image-upload.yaml`](../../pocs/2025/2025_justboil-me-image-upload-justboil-me-images-plugin-exposed-image-upload.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/justboil-me-image-upload.yaml
- https://github.com/vikdiesel/justboil.me
- https://s4e.io/tools/justboilme-images-plugin-exposed-image-upload-scanner
- https://forum.pkp.sfu.ca/t/tiny-mce-justboil-me-vulnerability/60534
- https://justboil.marketto.ru/
- https://cxsecurity.com/issue/WLB-2019020176
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/vulnerabilities/other/justboil-me-image-upload.yaml
- https://cxsecurity.com/issue/WLB-2019050108
- https://github.com/projectdiscovery/nuclei-templates/issues/12741
- https://forum.pkp.sfu.ca/t/justboil-me-image-upload-error/33738
- https://github.com/justboil
