---
title: 'kcfinder-exposure: KCFinder - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: KCFinder
published: '2026-01-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/kcfinder-exposure.yaml
biupoc_url: https://poc.biu.life/ti/BfVdBCAjuv-dTfDAieJF4WIq2JOt6XuiSDYAcJGbEzuFVFXRkCGsQPt4YTF6K0Bb2rmCKuk
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/kcfinder-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/kcfinder-exposure_28475
- https://github.com/sunhater/kcfinder
- https://www.exploit-db.com/exploits/15254
- https://nvd.nist.gov/vuln/detail/CVE-2019-14315
- https://www.exploit-db.com/exploits/27597
---

# kcfinder-exposure: KCFinder - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BfVdBCAjuv-dTfDAieJF4WIq2JOt6XuiSDYAcJGbEzuFVFXRkCGsQPt4YTF6K0Bb2rmCKuk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：KCFinder
- **收录日期**：2026-01-08
- **PoC 状态**：Public

## 描述

Detected publicly accessible KCFinder instances that may have allowed arbitrary file uploads and remote code execution (RCE).Exposure of KCFinder could have allowed an attacker to gain unauthorized access to the file manager and upload malicious files.

## PoC

```yaml
id: kcfinder-exposure

info:
  name: KCFinder - Exposure
  author: theamanrawat
  severity: high
  description: |
    Detected publicly accessible KCFinder instances that may have allowed arbitrary file uploads and remote code execution (RCE).Exposure of KCFinder could have allowed an attacker to gain unauthorized access to the file manager and upload malicious files.
  reference:
    - https://github.com/sunhater/kcfinder
  metadata:
    verified: true
    max-request: 6
  tags: exposure,kcfinder,file-upload,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"
      - "{{BaseURL}}/kcfinder/browse.php"
      - "{{BaseURL}}/assets/kcfinder/browse.php"
      - "{{BaseURL}}/lib/kcfinder/browse.php"
      - "{{BaseURL}}/admin/kcfinder/browse.php"
      - "{{BaseURL}}/includes/kcfinder/browse.php"

    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: word
        words:
          - "<title>KCFinder:"
          - "id=\"files\""
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100fba4c44a3af5f1cd45d7767b57df52ace0db3c500a204ca479079d2055be110c0220339aeb4f630f81648baed16283bf325564a73db9760e5ef3d41541b929421ff1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_kcfinder-exposure-kcfinder-exposure.yaml`](../../pocs/2026/2026_kcfinder-exposure-kcfinder-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/kcfinder-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/kcfinder-exposure_28475
- https://github.com/sunhater/kcfinder
- https://www.exploit-db.com/exploits/15254
- https://nvd.nist.gov/vuln/detail/CVE-2019-14315
- https://www.exploit-db.com/exploits/27597
