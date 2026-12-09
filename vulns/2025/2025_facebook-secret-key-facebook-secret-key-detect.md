---
title: 'facebook-secret-key: Facebook Secret Key - Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: facebook-secret-key
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/facebook/facebook-secret.yaml
biupoc_url: https://poc.biu.life/ti/kZVoXL-Ufhu7QepqcUu1X-Cc1INTlTcp4tFQSlHp28LAJVnlk9QuRYX48sr0FrD-RDIFUi9oM2gIzkq2wDKC9A
references:
- https://nuclei-templates.com/vulnerability/dast/
- https://www.scribd.com/document/750003702/nykaa
- https://developers.facebook.com/documentation/facebook-login/security
- https://stackoverflow.com/questions/3203649/where-can-i-find-my-facebook-application-id-and-secret-key
- https://developers.facebook.com/docs/development/create-an-app/app-dashboard/basic-settings/
- https://docs.gitguardian.com/secrets-detection/secrets-detection-engine/detectors/specifics/facebook_app_keys
- https://infosecwriteups.com/facebook-app-secret-exposed-in-glasswire-binary-e8a4e99afb27
- https://security.stackexchange.com/questions/19989/facebook-api-app-secret-possible-misuse
---

# facebook-secret-key: Facebook Secret Key - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kZVoXL-Ufhu7QepqcUu1X-Cc1INTlTcp4tFQSlHp28LAJVnlk9QuRYX48sr0FrD-RDIFUi9oM2gIzkq2wDKC9A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：facebook-secret-key
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Facebook secret key token was detected.

## PoC

```yaml
id: facebook-secret-key

info:
  name: Facebook Secret Key - Detect
  author: gaurang
  severity: low
  description: Facebook secret key token was detected.
  tags: keys,file,token,facebook

file:
  - extensions:
      - all

    extractors:
      - type: regex
        regex:
          - "(?i)(facebook|fb)(.{0,20})?(?-i)['\"][0-9a-f]{32}['\"]"
# digest: 4b0a004830460221008d179fbb0ec3d35927325a1e0cc836d0797bc7e334630c2245bcc3fdda453ed9022100feb9f6e5ba171b6fe823d907374c0f5ada50567491f4aa25081fbf9f65a55809:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_facebook-secret-key-facebook-secret-key-detect.yaml`](../../pocs/2025/2025_facebook-secret-key-facebook-secret-key-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/facebook/facebook-secret.yaml
- https://nuclei-templates.com/vulnerability/dast/
- https://www.scribd.com/document/750003702/nykaa
- https://developers.facebook.com/documentation/facebook-login/security
- https://stackoverflow.com/questions/3203649/where-can-i-find-my-facebook-application-id-and-secret-key
- https://developers.facebook.com/docs/development/create-an-app/app-dashboard/basic-settings/
- https://docs.gitguardian.com/secrets-detection/secrets-detection-engine/detectors/specifics/facebook_app_keys
- https://infosecwriteups.com/facebook-app-secret-exposed-in-glasswire-binary-e8a4e99afb27
- https://security.stackexchange.com/questions/19989/facebook-api-app-secret-possible-misuse
