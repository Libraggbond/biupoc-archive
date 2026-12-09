---
title: 'aws-buildspec-exposure: AWS CodeBuild Build Spec - Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: aws buildspec
published: '2026-01-16'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/aws-buildspec-exposure.yaml
biupoc_url: https://poc.biu.life/ti/VgmWNa7Xrlc2gwWNSHGkw9xJ9_rXO362jO66rV6Tdzkq4CWgbQJdX9SvOUa272BNp_ZPeNR2klFIKPWvLTde5UKdY3_j4w
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/aws-buildspec-exposure.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://cve.imfht.com/poc_detail/6cbd1b5c07317f28a2766171e1fd8ad59d50dc72
- https://s4e.io/tools/aws-codebuild-build-spec-exposure-detection-scanner
- https://docs.aws.amazon.com/codebuild/latest/userguide/build-spec-ref.html
- https://github.com/projectdiscovery/nuclei-templates
---

# aws-buildspec-exposure: AWS CodeBuild Build Spec - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VgmWNa7Xrlc2gwWNSHGkw9xJ9_rXO362jO66rV6Tdzkq4CWgbQJdX9SvOUa272BNp_ZPeNR2klFIKPWvLTde5UKdY3_j4w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：aws buildspec
- **收录日期**：2026-01-16
- **PoC 状态**：Public

## 描述

Detected the presence of the AWS CodeBuild buildspec.yml file. This file contains build commands and settings that may disclose sensitive information about the application's build process and infrastructure.

## PoC

```yaml
id: aws-buildspec-exposure

info:
  name: AWS CodeBuild Build Spec - Exposure
  author: theamanrawat
  severity: low
  description: |
    Detected the presence of the AWS CodeBuild buildspec.yml file. This file contains build commands and settings that may disclose sensitive information about the application's build process and infrastructure.
  reference:
    - https://docs.aws.amazon.com/codebuild/latest/userguide/build-spec-ref.html
  metadata:
    verified: true
    max-request: 2
  tags: aws,codebuild,exposure,config,devops,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/buildspec.yml"
      - "{{BaseURL}}/buildspec.yaml"

    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "version:"
          - "phases:"
          - "build:"
          - "commands:"
        condition: and

      - type: word
        part: header
        words:
          - "text/yaml"
          - "text/plain"
          - "application/x-yaml"
        condition: or
      - type: status
        status:
          - 200
# digest: 490a0046304402203f3d4d18784776b95995af079523a18c3bcef9d2c44b59bd70c787c088a96d2a02200b0c28e560a2977af682482a5867fc291df320e08d67f63914a78b6c83613202:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_aws-buildspec-exposure-aws-codebuild-build-spec-exposure.yaml`](../../pocs/2026/2026_aws-buildspec-exposure-aws-codebuild-build-spec-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/aws-buildspec-exposure.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://cve.imfht.com/poc_detail/6cbd1b5c07317f28a2766171e1fd8ad59d50dc72
- https://s4e.io/tools/aws-codebuild-build-spec-exposure-detection-scanner
- https://docs.aws.amazon.com/codebuild/latest/userguide/build-spec-ref.html
- https://github.com/projectdiscovery/nuclei-templates
