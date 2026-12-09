---
title: 'luftguitar-arbitrary-file-upload: Luftguitar CMS Arbitrary File Upload'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Luftguitar CMS
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/luftguitar-arbitrary-file-upload.yaml
biupoc_url: https://poc.biu.life/ti/YfKt_8i8Wn8WNmvZvgTJCXF8RdujFkgerIoOe_KQf-q17ZS7Bvei-1wEx3AelYuRaU281f84UbO9Rc5ASzu6bjBBfGyVSiPRqA88myc
references:
- https://www.exploit-db.com/exploits/14991
- https://www.exploit-db.com/papers/14993
- https://www.exploit-db.com/docs/english/14993-moaub-13---luftguitar-cms---vulnerability-upload-arbitrary-file.pdf
- https://blog.51cto.com/u_15127588/4381426
---

# luftguitar-arbitrary-file-upload: Luftguitar CMS Arbitrary File Upload

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YfKt_8i8Wn8WNmvZvgTJCXF8RdujFkgerIoOe_KQf-q17ZS7Bvei-1wEx3AelYuRaU281f84UbO9Rc5ASzu6bjBBfGyVSiPRqA88myc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Luftguitar CMS
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

A vulnerability in Luftguitar CMS allows remote unauthenticated users to upload files to the remote service via the 'ftb.imagegallery.aspx' endpoint.

## PoC

```yaml
id: luftguitar-arbitrary-file-upload

info:
  name: Luftguitar CMS Arbitrary File Upload
  author: pikpikcu
  severity: high
  description: A vulnerability in Luftguitar CMS allows remote unauthenticated users to upload files to the remote service via the 'ftb.imagegallery.aspx' endpoint.
  reference:
    - https://www.exploit-db.com/exploits/14991
  metadata:
    max-request: 1
  tags: luftguitar,edb,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/ftb.imagegallery.aspx"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>Insert Image</title>'
          - '<title>Image Gallery</title>'
        condition: or

      - type: status
        status:
          - 200
# digest: 4a0a00473045022027443f88af5dd409c493ca140e701dada04a8e38871d2c6e0f6124fd205545ef022100f651a67fae322ef718c7336937a383409c50280c21ba8adde099dd3860a326c4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_luftguitar-arbitrary-file-upload-luftguitar-cms-arbitrary-file-upload.yaml`](../../pocs/2025/2025_luftguitar-arbitrary-file-upload-luftguitar-cms-arbitrary-file-upload.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/luftguitar-arbitrary-file-upload.yaml
- https://www.exploit-db.com/exploits/14991
- https://www.exploit-db.com/papers/14993
- https://www.exploit-db.com/docs/english/14993-moaub-13---luftguitar-cms---vulnerability-upload-arbitrary-file.pdf
- https://blog.51cto.com/u_15127588/4381426
