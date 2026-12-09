---
title: 'unauthenticated-tensorboard: Tensorflow Tensorboard - Unauthenticated Access'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Tensorflow Tensorboard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauthenticated-tensorboard.yaml
biupoc_url: https://poc.biu.life/ti/kj-YDOuDj4VIHtM_NgEieXI4BEHnUnI2wjeWtDmZudO2Rb37iP7daJgFYzIP65ocQ5O-GQo5bM_mc6GIsuaChy3g_JVOB_v1mAYoig
references:
- https://github.com/Elsfa7-110/kenzer-templates/blob/main/nuclei/unauthenticated-tensorboard.yaml
- https://www.researchgate.net/figure/Example-of-an-unauthenticated-TensorBoard-interface_fig2_337771481
- https://medium.com/hackingodyssey/ai-security-in-the-wild-1-bf1f0fe22bbd
- https://www.academia.edu/41210817/Measuring_Artificial_Intelligence_and_Machine_Learning_Implementation_Security_on_the_Internet
- https://github.com/tensorflow/tensorboard/issues/267
- https://www.c3se.chalmers.se/documentation/software/machine_learning/tensorboard/
- https://nvd.nist.gov/vuln/detail/CVE-2022-36016
---

# unauthenticated-tensorboard: Tensorflow Tensorboard - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kj-YDOuDj4VIHtM_NgEieXI4BEHnUnI2wjeWtDmZudO2Rb37iP7daJgFYzIP65ocQ5O-GQo5bM_mc6GIsuaChy3g_JVOB_v1mAYoig) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Tensorflow Tensorboard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Tensorflow Tensorboard was able to be accessed with no authentication requirements in place.

## PoC

```yaml
id: unauthenticated-tensorboard

info:
  name: Tensorflow Tensorboard - Unauthenticated Access
  author: dhiyaneshDk
  severity: high
  description: Tensorflow Tensorboard was able to be accessed with no authentication requirements in place.
  metadata:
    max-request: 1
  tags: tensorflow,tensorboard,unauth,misconfig,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/data/plugins_listing'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'scalars'
          - 'loading_mechanism'
          - 'custom_scalars'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100cded55c9fbe2c06ed5180d5b2449515d7cb1ec5c66ad17dd6c970a795e29cb3b022005dbbdfd5b3b8a2766f4e496e237c78f08c1dfbffdad3d6aa8239ea93eae5da4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauthenticated-tensorboard-tensorflow-tensorboard-unauthenticated-access.yaml`](../../pocs/2025/2025_unauthenticated-tensorboard-tensorflow-tensorboard-unauthenticated-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauthenticated-tensorboard.yaml
- https://github.com/Elsfa7-110/kenzer-templates/blob/main/nuclei/unauthenticated-tensorboard.yaml
- https://www.researchgate.net/figure/Example-of-an-unauthenticated-TensorBoard-interface_fig2_337771481
- https://medium.com/hackingodyssey/ai-security-in-the-wild-1-bf1f0fe22bbd
- https://www.academia.edu/41210817/Measuring_Artificial_Intelligence_and_Machine_Learning_Implementation_Security_on_the_Internet
- https://github.com/tensorflow/tensorboard/issues/267
- https://www.c3se.chalmers.se/documentation/software/machine_learning/tensorboard/
- https://nvd.nist.gov/vuln/detail/CVE-2022-36016
