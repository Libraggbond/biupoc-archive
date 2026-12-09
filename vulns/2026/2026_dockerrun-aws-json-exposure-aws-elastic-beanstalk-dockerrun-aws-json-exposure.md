---
title: 'dockerrun-aws-json-exposure: AWS Elastic Beanstalk Dockerrun.aws.json - Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: AWS Elastic Beanstalk
published: '2026-02-03'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/dockerrun-aws-json-exposure.yaml
biupoc_url: https://poc.biu.life/ti/Ax9luHvcnRXzQNxO0pbZL5Uq7gPw7wibAcjGAseSFzy4yb6391XtEOisu3yXp0EvM9SeE_z6l2_fTfRW8xh_AulisoKIuiSv-LHx5EPz2VUmBWJMYSonlAR7
references:
- https://pentest-tools.com/vulnerabilities-exploits/aws-elastic-beanstalk-dockerrunawsjson-exposure_28751
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposures/configs/dockerrun-aws-json-exposure.yaml
- https://beaglesecurity.com/blog/vulnerability/dockerrun-aws-configuration-exposure.html
- https://s4e.io/tools/aws-elastic-beanstalk-dockerrunawsjson-exposure-detection-scanner
- https://www.tenable.com/plugins/was/113125
- https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/create_deploy_docker_v2config.html
- https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/single-container-docker-configuration.html
---

# dockerrun-aws-json-exposure: AWS Elastic Beanstalk Dockerrun.aws.json - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Ax9luHvcnRXzQNxO0pbZL5Uq7gPw7wibAcjGAseSFzy4yb6391XtEOisu3yXp0EvM9SeE_z6l2_fTfRW8xh_AulisoKIuiSv-LHx5EPz2VUmBWJMYSonlAR7) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：AWS Elastic Beanstalk
- **收录日期**：2026-02-03
- **PoC 状态**：Public

## 描述

Detected AWS Elastic Beanstalk Dockerrun.aws.json configuration file was publicly accessible, potentially revealing Docker container definitions, image names, hostnames, port mappings, and infrastructure details.

## PoC

```yaml
id: dockerrun-aws-json-exposure

info:
  name: AWS Elastic Beanstalk Dockerrun.aws.json - Exposure
  author: 0x_Akoko
  severity: medium
  description: |
    Detected AWS Elastic Beanstalk Dockerrun.aws.json configuration file was publicly accessible, potentially revealing Docker container definitions, image names, hostnames, port mappings, and infrastructure details.
  reference:
    - https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/create_deploy_docker_v2config.html
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 2
    shodan-query: html:"AWSEBDockerrunVersion"
    fofa-query: body="AWSEBDockerrunVersion"
  tags: aws,docker,config,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/Dockerrun.aws.json"
      - "{{BaseURL}}/static/Dockerrun.aws.json"

    stop-at-first-match: true

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_any(content_type, "application/json", "text/plain")'
          - 'contains_all(body, "AWSEBDockerrunVersion", "containerDefinitions", "image")'
        condition: and
# digest: 4a0a0047304502210087b79b8ec7b7ac87bb7a61110d6847d6a30896068be88d52de605b977ba4d00402202a5f714f5ade3f51d5487aa5ad4f7aa0b6da79834901d675918b8e3af2bd66ad:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_dockerrun-aws-json-exposure-aws-elastic-beanstalk-dockerrun-aws-json-exposure.yaml`](../../pocs/2026/2026_dockerrun-aws-json-exposure-aws-elastic-beanstalk-dockerrun-aws-json-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/dockerrun-aws-json-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/aws-elastic-beanstalk-dockerrunawsjson-exposure_28751
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposures/configs/dockerrun-aws-json-exposure.yaml
- https://beaglesecurity.com/blog/vulnerability/dockerrun-aws-configuration-exposure.html
- https://s4e.io/tools/aws-elastic-beanstalk-dockerrunawsjson-exposure-detection-scanner
- https://www.tenable.com/plugins/was/113125
- https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/create_deploy_docker_v2config.html
- https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/single-container-docker-configuration.html
