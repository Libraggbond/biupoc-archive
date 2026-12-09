---
title: 'cloudinary-basic-auth: Cloudinary Basic Authorization - Detect'
cve: ''
severity: 高危
type: ''
vendor: ''
product: cloudinary basic auth
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/cloudinary.yaml
biupoc_url: https://poc.biu.life/ti/GcIMRT4l5GixEopSWRQnVaGyS7MVNPkd2o1JALxcQSnUipUVjVBXjR6IYUQ8fUZ-ywDmyhGoNa9qEr4UbjzdW-CBF_GlgYB5mMWY
references:
- https://github.com/six2dez/burp-bounty-profiles/blob/master/Cloudinary_Basic_Auth.bb
- https://cloudinary.com/documentation/authentication_signatures
- https://support.cloudinary.com/hc/en-us/articles/360021298511-Using-the-Authorization-header
- https://cloudinary.com/documentation/control_access_to_media
- https://docs.gitguardian.com/secrets-detection/secrets-detection-engine/detectors/specifics/cloudinary_api_keys
- https://jaimepolop.github.io/RExpository/
- https://newreleases.io/project/pypi/apkleaks/release/2.5.0
---

# cloudinary-basic-auth: Cloudinary Basic Authorization - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GcIMRT4l5GixEopSWRQnVaGyS7MVNPkd2o1JALxcQSnUipUVjVBXjR6IYUQ8fUZ-ywDmyhGoNa9qEr4UbjzdW-CBF_GlgYB5mMWY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：cloudinary basic auth
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Cloudinary basic authorization token was detected.

## PoC

```yaml
id: cloudinary-basic-auth

info:
  name: Cloudinary Basic Authorization - Detect
  author: gaurang
  severity: high
  description: Cloudinary basic authorization token was detected.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N
    cvss-score: 7.5
    cwe-id: CWE-200
  tags: keys,file,token,cloudinary
file:
  - extensions:
      - all

    extractors:
      - type: regex
        regex:
          - "cloudinary://[0-9]{15}:[0-9A-Za-z\\-_]+@[0-9A-Za-z\\-_]+"

# Enhanced by md on 2023/05/04
# digest: 4a0a00473045022100d3af3d7f2a0b15c10efd3650bb34ae44fc9601a9356dce6da874313401e1e68402203fa6a733ecd3ecd0d327ac7d3d2bc61bd68763a1b39ea27952c91366a5dcd019:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cloudinary-basic-auth-cloudinary-basic-authorization-detect.yaml`](../../pocs/2025/2025_cloudinary-basic-auth-cloudinary-basic-authorization-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/cloudinary.yaml
- https://github.com/six2dez/burp-bounty-profiles/blob/master/Cloudinary_Basic_Auth.bb
- https://cloudinary.com/documentation/authentication_signatures
- https://support.cloudinary.com/hc/en-us/articles/360021298511-Using-the-Authorization-header
- https://cloudinary.com/documentation/control_access_to_media
- https://docs.gitguardian.com/secrets-detection/secrets-detection-engine/detectors/specifics/cloudinary_api_keys
- https://jaimepolop.github.io/RExpository/
- https://newreleases.io/project/pypi/apkleaks/release/2.5.0
