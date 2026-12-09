---
title: 'ueditor-file-upload: UEditor - Arbitrary File Upload'
cve: ''
severity: 高危
type: ''
vendor: baidu
product: UEDitor
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/ueditor-file-upload.yaml
biupoc_url: https://poc.biu.life/ti/v4M1QEsuiRdKSNSixE7rlhV7JOLsLx32704wtgbGC228kFzcfQt7stPwt3-rdiPae7azIZrEBTL98KG4Wbxp7TJSQpG3
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/ueditor-arbitrary-file-upload.yaml
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=1691&id=1520
- https://nvd.nist.gov/vuln/detail/CVE-2025-29287
- https://github.com/projectdiscovery/nuclei-templates/issues/12336
- https://www.sentinelone.com/vulnerability-database/cve-2025-29287/
- https://www.cvedetails.com/cve/CVE-2025-29287/
- https://nvd.nist.gov/vuln/detail/cve-2024-41577
- https://vulners.com/myhack58/MYHACK58:62201891269
- https://cn-sec.com/archives/2102258.html
- https://github.com/advisories/GHSA-3922-2r6r-r4fv
---

# ueditor-file-upload: UEditor - Arbitrary File Upload

> 数据来源：[BiuPoC](https://poc.biu.life/ti/v4M1QEsuiRdKSNSixE7rlhV7JOLsLx32704wtgbGC228kFzcfQt7stPwt3-rdiPae7azIZrEBTL98KG4Wbxp7TJSQpG3) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：UEDitor
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

UEditor contains an arbitrary file upload vulnerability. An attacker can upload arbitrary files to the server, which in turn can be used to make the application execute file content as code, As a result, an attacker can possibly obtain sensitive information, modify data, and/or execute unauthorized operations.

## PoC

```yaml
id: ueditor-file-upload

info:
  name: UEditor - Arbitrary File Upload
  author: princechaddha
  severity: high
  description: UEditor contains an arbitrary file upload vulnerability. An attacker can upload arbitrary files to the server, which in turn can be used to make the application execute file content as code, As a result, an attacker can possibly obtain sensitive information, modify data, and/or execute unauthorized operations.
  reference:
    - https://zhuanlan.zhihu.com/p/85265552
    - https://www.freebuf.com/vuls/181814.html
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H
    cvss-score: 8.8
    cwe-id: CWE-434
  metadata:
    max-request: 1
  tags: ueditor,fileupload,intrusive,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/ueditor/net/controller.ashx?action=catchimage&encode=utf-8"

    matchers-condition: and
    matchers:
      - type: status
        status:
          - 200

      - type: word
        words:
          - "没有指定抓取源"
        part: body
# digest: 4a0a004730450220396f97b2adc2cd19e5f9128fda595fc9dc849131c22626f6a66de58265e441cc022100b318fe2495b418e732c6f4fec0f96e438ff7952eb5d2361740edfd4570ed8224:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ueditor-file-upload-ueditor-arbitrary-file-upload.yaml`](../../pocs/2025/2025_ueditor-file-upload-ueditor-arbitrary-file-upload.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/ueditor-file-upload.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/ueditor-arbitrary-file-upload.yaml
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=1691&id=1520
- https://nvd.nist.gov/vuln/detail/CVE-2025-29287
- https://github.com/projectdiscovery/nuclei-templates/issues/12336
- https://www.sentinelone.com/vulnerability-database/cve-2025-29287/
- https://www.cvedetails.com/cve/CVE-2025-29287/
- https://nvd.nist.gov/vuln/detail/cve-2024-41577
- https://vulners.com/myhack58/MYHACK58:62201891269
- https://cn-sec.com/archives/2102258.html
- https://github.com/advisories/GHSA-3922-2r6r-r4fv
