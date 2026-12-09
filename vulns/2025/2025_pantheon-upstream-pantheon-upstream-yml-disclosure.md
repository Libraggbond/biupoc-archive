---
title: 'pantheon-upstream: Pantheon upstream.yml Disclosure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: pantheon-upstream
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/pantheon-upstream.yaml
biupoc_url: https://poc.biu.life/ti/W-aFR5q0blR-5xpR16hcTGhxNTrBFjEoyby_yu16udW1eLQacmqhXJuFnN27S4F5j3oOh-MxD8unGFOvIbtC
references:
- https://docs.pantheon.io/pantheon-yml
- https://github.com/pantheon-systems/drops-6/blob/master/pantheon.upstream.yml
- https://docs.pantheon.io/guides/custom-upstream/maintain-custom-upstream
- https://github.com/ASU/webspark-drops-drupal8/blob/master/pantheon.upstream.yml
- https://docs.pantheon.io/guides/integrated-composer/ic-upstreams
- https://github.com/pantheon-upstreams/drupal-composer-managed/blob/main/pantheon.upstream.yml
- https://www.chapterthree.com/blog/pantheon-migrations-custom-upstream
- https://docs.pantheon.io/guides/custom-upstream
- https://github.com/OpenProducer/newspack-platform/blob/master/pantheon.upstream.yml
---

# pantheon-upstream: Pantheon upstream.yml Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/W-aFR5q0blR-5xpR16hcTGhxNTrBFjEoyby_yu16udW1eLQacmqhXJuFnN27S4F5j3oOh-MxD8unGFOvIbtC) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：pantheon-upstream
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Public Pantheon YAML Configuration Files might include sensitive info

## PoC

```yaml
id: pantheon-upstream

info:
  name: Pantheon upstream.yml Disclosure
  author: DhiyaneshDK
  severity: low
  description: Public Pantheon YAML Configuration Files might include sensitive info
  reference:
    - https://pantheon.io/docs/pantheon-yml
  metadata:
    verified: true
    max-request: 1
    google-query: intitle:"index of" "pantheon.upstream.yml"
  tags: exposure,devops,patheon,config,files,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/pantheon.upstream.yml"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'database:'
          - 'protected_web_paths:'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a004730450220660c8958e513b5d66d2b68d11d52467a9acf906f6764ba2c071eb388a6e957ee022100c5870f9bcb16138d529574feece00e3f0a8b21fa77aeb9fc7ec1096e2aabc8e4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_pantheon-upstream-pantheon-upstream-yml-disclosure.yaml`](../../pocs/2025/2025_pantheon-upstream-pantheon-upstream-yml-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/pantheon-upstream.yaml
- https://docs.pantheon.io/pantheon-yml
- https://github.com/pantheon-systems/drops-6/blob/master/pantheon.upstream.yml
- https://docs.pantheon.io/guides/custom-upstream/maintain-custom-upstream
- https://github.com/ASU/webspark-drops-drupal8/blob/master/pantheon.upstream.yml
- https://docs.pantheon.io/guides/integrated-composer/ic-upstreams
- https://github.com/pantheon-upstreams/drupal-composer-managed/blob/main/pantheon.upstream.yml
- https://www.chapterthree.com/blog/pantheon-migrations-custom-upstream
- https://docs.pantheon.io/guides/custom-upstream
- https://github.com/OpenProducer/newspack-platform/blob/master/pantheon.upstream.yml
