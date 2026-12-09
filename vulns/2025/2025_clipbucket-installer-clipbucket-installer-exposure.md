---
title: 'clipbucket-installer: ClipBucket Installer - Exposure'
cve: ''
severity: 高危
type: ''
vendor: clip-bucket
product: clipbucket-installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/clipbucket-installer.yaml
biupoc_url: https://poc.biu.life/ti/jm5FkR7SsDFy_mTj5hNLWiBsCBV3sQnyatqkKL3XSGPWCBlk4amBmv5-no0x8hIC616jJ_LpsZDTo2k9BwOZp4Pu
references:
- https://s4e.io/tools/clipbucket-web-installer-scanner
- https://github.com/MacWarrior/clipbucket-v5/security/advisories/GHSA-98vm-2xqm-xrcc
- https://www.exploit-db.com/exploits/52435
- https://nvd.nist.gov/vuln/detail/CVE-2025-21624
- https://sekuro.io/blog/critial-cves-clipbucket-v5/
- https://medium.com/@mukund.s1337/cve-2025-55912-clipbucket-5-5-0-unauthenticated-arbitrary-file-upload-rce-720c0c0fbc58
- https://clipbucket.com/cb-install-requirements
- https://sec-consult.com/vulnerability-lab/advisory/os-command-injection-arbitrary-file-upload-sql-injection-in-clipbucket/
- https://www.rapid7.com/db/modules/exploit/unix/webapp/clipbucket_upload_exec/
---

# clipbucket-installer: ClipBucket Installer - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jm5FkR7SsDFy_mTj5hNLWiBsCBV3sQnyatqkKL3XSGPWCBlk4amBmv5-no0x8hIC616jJ_LpsZDTo2k9BwOZp4Pu) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：clipbucket-installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

ClipBucket is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: clipbucket-installer

info:
  name: ClipBucket Installer - Exposure
  author: DhiyaneshDk
  severity: high
  description: ClipBucket is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:clip-bucket:clipbucket:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: clip-bucket
    product: clipbucket
    shodan-query: http.favicon.hash:538583492
    fofa-query: icon_hash="538583492"
  tags: misconfig,clipbucket,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/cb_install/'

    matchers-condition: and
    matchers:
      - type: regex
        part: body
        regex:
          - '<title>ClipBucket ([a-z0-9.]+) STABLE Installer</title>'

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100c3bfaa06567c21f037f3059650677291fcf1d2b55025f2dd264338d942d578a8022011b192e87b24e6e4724a15691059f6292719a23ab62f90397e9afb34448b28a1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_clipbucket-installer-clipbucket-installer-exposure.yaml`](../../pocs/2025/2025_clipbucket-installer-clipbucket-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/clipbucket-installer.yaml
- https://s4e.io/tools/clipbucket-web-installer-scanner
- https://github.com/MacWarrior/clipbucket-v5/security/advisories/GHSA-98vm-2xqm-xrcc
- https://www.exploit-db.com/exploits/52435
- https://nvd.nist.gov/vuln/detail/CVE-2025-21624
- https://sekuro.io/blog/critial-cves-clipbucket-v5/
- https://medium.com/@mukund.s1337/cve-2025-55912-clipbucket-5-5-0-unauthenticated-arbitrary-file-upload-rce-720c0c0fbc58
- https://clipbucket.com/cb-install-requirements
- https://sec-consult.com/vulnerability-lab/advisory/os-command-injection-arbitrary-file-upload-sql-injection-in-clipbucket/
- https://www.rapid7.com/db/modules/exploit/unix/webapp/clipbucket_upload_exec/
