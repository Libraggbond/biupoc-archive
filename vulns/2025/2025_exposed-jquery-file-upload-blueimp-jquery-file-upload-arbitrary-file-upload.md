---
title: 'exposed-jquery-file-upload: BlueImp jQuery-File-Upload - Arbitrary File Upload'
cve: ''
severity: 高危
type: ''
vendor: ''
product: BlueImp jQuery-File-Upload
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/exposed-jquery-file-upload.yaml
biupoc_url: https://poc.biu.life/ti/9O7SVT07Hj4W7PgzRaA8c7b4k9bAtdRf7wlOyy4f-60SCf1JJzGeWH4Rs1y3YZ_3tQTHBJh_FoIYYzW3ZXzQLw00SXsK8JNRlLtlVT86EmY8HAfKQ4Zn
references:
- https://www.rapid7.com/db/modules/exploit/unix/webapp/jquery_file_upload/
- https://github.com/blueimp/jquery-file-upload
- https://www.sonicwall.com/blog/jquery-plugin-vulnerability-actively-exploited-for-few-years
- https://chrissymorgan.co.uk/2018/11/25/unauthenticated-arbitrary-file-upload-vulnerability-in-blueimp-jquery-file-upload-v9-22-0/
- https://support.alertlogic.com/hc/en-us/articles/360018282412-10-22-18-jQuery-Plugin-Code-Arbitrary-File-Upload
- https://www.exploit-db.com/exploits/45584
- https://nvd.nist.gov/vuln/detail/CVE-2018-9206
- https://github.com/advisories/GHSA-4cj8-g9cp-v5wr
- https://github.com/blueimp/jQuery-File-Upload/blob/master/VULNERABILITIES.md
- https://www.exploit-db.com/exploits/45790
---

# exposed-jquery-file-upload: BlueImp jQuery-File-Upload - Arbitrary File Upload

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9O7SVT07Hj4W7PgzRaA8c7b4k9bAtdRf7wlOyy4f-60SCf1JJzGeWH4Rs1y3YZ_3tQTHBJh_FoIYYzW3ZXzQLw00SXsK8JNRlLtlVT86EmY8HAfKQ4Zn) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：BlueImp jQuery-File-Upload
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

BlueImp jQuery-File-Upload does not require validation to upload files to the server and does not exclude file types, which can lead to a remote code execution vulnerability.

## PoC

```yaml
id: exposed-jquery-file-upload

info:
  name: BlueImp jQuery-File-Upload - Arbitrary File Upload
  author: dhiyaneshDk
  severity: critical
  description: BlueImp jQuery-File-Upload does not require validation to upload files to the server and  does not exclude file types, which can lead to a remote code execution vulnerability.
  reference:
    - https://www.exploit-db.com/exploits/45584
    - https://github.com/blueimp/jQuery-File-Upload/blob/master/server/php/UploadHandler.php
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H
    cvss-score: 9.8
    cwe-id: CWE-434
  metadata:
    max-request: 1
  tags: exposure,jquery,edb,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/jquery-file-upload/server/php/"

    matchers-condition: and
    matchers:
      - type: regex
        regex:
          - '^{\"files\":'
        part: body

      - type: word
        words:
          - "text/plain"
        part: header
# digest: 4b0a00483046022100b94b260d4f9cbed33e0edfd1a865c5506e16e2c34486d62880955fd63d97cf73022100959b91ad139b88a83033dc488d100915fb46a0711442264da10456d1ea8d3454:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_exposed-jquery-file-upload-blueimp-jquery-file-upload-arbitrary-file-upload.yaml`](../../pocs/2025/2025_exposed-jquery-file-upload-blueimp-jquery-file-upload-arbitrary-file-upload.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/exposed-jquery-file-upload.yaml
- https://www.rapid7.com/db/modules/exploit/unix/webapp/jquery_file_upload/
- https://github.com/blueimp/jquery-file-upload
- https://www.sonicwall.com/blog/jquery-plugin-vulnerability-actively-exploited-for-few-years
- https://chrissymorgan.co.uk/2018/11/25/unauthenticated-arbitrary-file-upload-vulnerability-in-blueimp-jquery-file-upload-v9-22-0/
- https://support.alertlogic.com/hc/en-us/articles/360018282412-10-22-18-jQuery-Plugin-Code-Arbitrary-File-Upload
- https://www.exploit-db.com/exploits/45584
- https://nvd.nist.gov/vuln/detail/CVE-2018-9206
- https://github.com/advisories/GHSA-4cj8-g9cp-v5wr
- https://github.com/blueimp/jQuery-File-Upload/blob/master/VULNERABILITIES.md
- https://www.exploit-db.com/exploits/45790
