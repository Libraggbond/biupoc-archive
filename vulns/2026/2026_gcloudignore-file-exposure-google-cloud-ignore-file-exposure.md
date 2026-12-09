---
title: 'gcloudignore-file-exposure: Google Cloud Ignore File Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: gcloudignore-file-exposure
published: '2026-01-16'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/gcloudignore-file.yaml
biupoc_url: https://poc.biu.life/ti/rizsB6V5GKiamGm6c6idXBGMfCVm0OKlUikg_4AQNwy2UTHbRCNwHgIPcqKv_Nc-P_6VpDYO4CYGDqWB9uYJVDQLZoi5oqkAOMo
references:
- https://pentest-tools.com/vulnerabilities-exploits/google-cloud-ignore-file-exposure_28564
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/gcloudignore-file.yaml
- https://docs.cloud.google.com/sdk/gcloud/reference/topic/gcloudignore
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/20947672430
- https://8thlight.com/insights/effective-use-and-debugging-of-gcloudignore-dockerignore-and-gitignore
- https://www.bacancytechnology.com/qanda/cloud/exclude-a-file-from-deploy-in-gcloud
- https://stackoverflow.com/questions/56751106/how-to-include-files-in-gcloudignore-that-are-ignored-in-gitignore
---

# gcloudignore-file-exposure: Google Cloud Ignore File Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rizsB6V5GKiamGm6c6idXBGMfCVm0OKlUikg_4AQNwy2UTHbRCNwHgIPcqKv_Nc-P_6VpDYO4CYGDqWB9uYJVDQLZoi5oqkAOMo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：gcloudignore-file-exposure
- **收录日期**：2026-01-16
- **PoC 状态**：Public

## 描述

Detected exposed .gcloudignore files which may reveal directory structure,deployment configurations, and sensitive project information used by Google Cloud SDK (gcloud) during deployments.

## PoC

```yaml
id: gcloudignore-file-exposure

info:
  name: Google Cloud Ignore File Exposure
  author: DhiyaneshDK
  severity: low
  description: |
    Detected exposed .gcloudignore files which may reveal directory structure,deployment configurations, and sensitive project information used by Google Cloud SDK (gcloud) during deployments.
  reference:
    - https://cloud.google.com/sdk/gcloud/reference/topic/gcloudignore
  metadata:
    verified: true
    max-request: 1
  tags: exposure,gcloud,google,config,files,cloud,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.gcloudignore"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "deployment"
          - "Cloud Build"
        condition: or

      - type: word
        part: content_type
        words:
          - "application/octet-stream"

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100962a59ca63749b85340b1afadcb47cc2638c016ecd8afc3a2e937e549d157efa022100f6e580e4345812a0ed7fe900fb8750f118a23ea0c4f1c7579e155b29002b0a6d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_gcloudignore-file-exposure-google-cloud-ignore-file-exposure.yaml`](../../pocs/2026/2026_gcloudignore-file-exposure-google-cloud-ignore-file-exposure.yaml)


## 参考链接

- https://pentest-tools.com/vulnerabilities-exploits/google-cloud-ignore-file-exposure_28564
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/gcloudignore-file.yaml
- https://docs.cloud.google.com/sdk/gcloud/reference/topic/gcloudignore
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/20947672430
- https://8thlight.com/insights/effective-use-and-debugging-of-gcloudignore-dockerignore-and-gitignore
- https://www.bacancytechnology.com/qanda/cloud/exclude-a-file-from-deploy-in-gcloud
- https://stackoverflow.com/questions/56751106/how-to-include-files-in-gcloudignore-that-are-ignored-in-gitignore
