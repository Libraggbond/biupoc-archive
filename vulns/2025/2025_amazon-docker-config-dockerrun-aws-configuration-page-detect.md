---
title: 'amazon-docker-config: Dockerrun AWS Configuration Page - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: amazon-docker
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/amazon-docker-config.yaml
biupoc_url: https://poc.biu.life/ti/7qzlfroJGHAgeKtQFAy7fw33sWLRsTI2HON4bWvAP23DnA9Km_VK3DCOPHztvXwkYvZY-5PDsp1KAaAZFJMu5DgwJi7LB7wUHEnW33q4Ymk
references:
- https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/create_deploy_docker_v2config.html
- https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/single-container-docker-configuration.html
- https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/create_deploy_docker.container.console.html
- https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/create_deploy_docker_ecs_config.html
- https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/docker-configuration.remote-repo.html
- https://stackoverflow.com/questions/62867777/setting-up-dockerrun-aws-json-in-elastic-beanstalk-environment-for-multi-contain
- https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/docker-multicontainer-migration.html
- https://github.com/saidsef/aws-elastic-beanstalk-sample-templates
---

# amazon-docker-config: Dockerrun AWS Configuration Page - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7qzlfroJGHAgeKtQFAy7fw33sWLRsTI2HON4bWvAP23DnA9Km_VK3DCOPHztvXwkYvZY-5PDsp1KAaAZFJMu5DgwJi7LB7wUHEnW33q4Ymk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：amazon-docker
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Dockerrun AWS configuration page was detected.

## PoC

```yaml
id: amazon-docker-config

info:
  name: Dockerrun AWS Configuration Page - Detect
  author: pdteam
  severity: medium
  description: Dockerrun AWS configuration page was detected.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 1
  tags: config,exposure,aws,devops,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/Dockerrun.aws.json'

    matchers:
      - type: word
        words:
          - 'AWSEBDockerrunVersion'
          - 'containerDefinitions'
        condition: and
# digest: 4a0a00473045022100a1f5b7d79ba30f31c57c7869b79fbab25296ef959c5c766aafcb496c91b5a10e022076fd85053f04e3844bc11a95ca8117baf421b8987719d46d77ac160e17c8ef06:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_amazon-docker-config-dockerrun-aws-configuration-page-detect.yaml`](../../pocs/2025/2025_amazon-docker-config-dockerrun-aws-configuration-page-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/amazon-docker-config.yaml
- https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/create_deploy_docker_v2config.html
- https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/single-container-docker-configuration.html
- https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/create_deploy_docker.container.console.html
- https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/create_deploy_docker_ecs_config.html
- https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/docker-configuration.remote-repo.html
- https://stackoverflow.com/questions/62867777/setting-up-dockerrun-aws-json-in-elastic-beanstalk-environment-for-multi-contain
- https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/docker-multicontainer-migration.html
- https://github.com/saidsef/aws-elastic-beanstalk-sample-templates
