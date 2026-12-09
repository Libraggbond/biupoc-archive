---
title: 'yonyou-nc-baseapp-deserialization: Yonyou NC BaseApp UploadServlet - Deserialization Detect'
cve: ''
severity: 高危
type: ''
vendor: yonyou
product: Yonyou NC BaseApp
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/yonyou/yonyou-nc-baseapp-deserialization.yaml
biupoc_url: https://poc.biu.life/ti/sLimfJ4eMvQgub3ZHQ2qvOt8WqKqwO6p324LHdGNcAE6GN85Q7H2O_Mzkt2DDGPiEZsc0BFeNe9j_eptPoAVIAUwFLg7QJGZXTuA4-cjPfhT65WCel7PINlFxzil4x5osdk
references:
- https://github.com/emadshanab/goby-poc/blob/main/Yonyou-NC-BaseApp-UploadServlet-Deserialization-RCE.json
- https://s4e.io/tools/yonyou-nc-baseapp-deserialization-of-untrusted-data
- https://github.com/SleepingBag945/dddd
- https://mygit.osfipin.com/release/121573780
- https://github.com/emadshanab/goby-poc
- https://github.com/SleepingBag945/dddd/blob/main/Update.md
---

# yonyou-nc-baseapp-deserialization: Yonyou NC BaseApp UploadServlet - Deserialization Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sLimfJ4eMvQgub3ZHQ2qvOt8WqKqwO6p324LHdGNcAE6GN85Q7H2O_Mzkt2DDGPiEZsc0BFeNe9j_eptPoAVIAUwFLg7QJGZXTuA4-cjPfhT65WCel7PINlFxzil4x5osdk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Yonyou NC BaseApp
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Yonyou NC is an enterprise-level management software, widely used in large and medium-sized enterprises.Realize modeling, development, inheritance, operation, management integration of IT solution information platform.UFIDA NC for C/S architecture, the use of Java programming language development, the client can directly use UClient, the server interface for HTTP.A page of UFIDA NC6.5, there is arbitrary file upload vulnerability.The cause of vulnerability is that there is no type restriction at the uploading file, and an attacker without authentication can take advantage of this vulnerability by sending special data packets to the target system, and a remote attacker who successfully takes advantage of this vulnerability can upload any file to the target system to execute commands.

## PoC

```yaml
id: yonyou-nc-baseapp-deserialization

info:
  name: Yonyou NC BaseApp UploadServlet - Deserialization Detect
  author: SleepingBag945
  severity: high
  description: |
    Yonyou NC is an enterprise-level management software, widely used in large and medium-sized enterprises.Realize modeling, development, inheritance, operation, management integration of IT solution information platform.UFIDA NC for C/S architecture, the use of Java programming language development, the client can directly use UClient, the server interface for HTTP.A page of UFIDA NC6.5, there is arbitrary file upload vulnerability.The cause of vulnerability is that there is no type restriction at the uploading file, and an attacker without authentication can take advantage of this vulnerability by sending special data packets to the target system, and a remote attacker who successfully takes advantage of this vulnerability can upload any file to the target system to execute commands.
  reference:
    - https://github.com/cqr-cryeye-forks/goby-pocs/blob/main/Yonyou-NC-BaseApp-UploadServlet-Deserialization-RCE.json
  classification:
    cpe: cpe:2.3:a:yonyou:ufida-nc:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: yonyou
    product: ufida-nc
    fofa-query: app="Yonyou-UFIDA-NC"
  tags: yonyou,nc,fileupload,baseapp,deserialization,intrusive,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/service/~baseapp/UploadServlet"

    matchers:
      - type: dsl
        dsl:
          - 'status_code_1 == 200 && contains_all(body_1,"java.io","EOFExceptionYI")'
        condition: and
# digest: 4a0a0047304502201996e390c0d6f023e6168bf1bff464e48e427277514b48ce892cab158b65ae7002210089df5d4ddd6464ac2bfadd3d60d7b4e2eb18d9a4b2db3da07ad43ddc54810534:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_yonyou-nc-baseapp-deserialization-yonyou-nc-baseapp-uploadservlet-deserialization-detect.yaml`](../../pocs/2025/2025_yonyou-nc-baseapp-deserialization-yonyou-nc-baseapp-uploadservlet-deserialization-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/yonyou/yonyou-nc-baseapp-deserialization.yaml
- https://github.com/emadshanab/goby-poc/blob/main/Yonyou-NC-BaseApp-UploadServlet-Deserialization-RCE.json
- https://s4e.io/tools/yonyou-nc-baseapp-deserialization-of-untrusted-data
- https://github.com/SleepingBag945/dddd
- https://mygit.osfipin.com/release/121573780
- https://github.com/emadshanab/goby-poc
- https://github.com/SleepingBag945/dddd/blob/main/Update.md
