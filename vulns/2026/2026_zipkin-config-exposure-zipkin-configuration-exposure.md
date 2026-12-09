---
title: 'zipkin-config-exposure: Zipkin Configuration - Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: zipkin-config-exposure
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/zipkin-config-exposure.yaml
biupoc_url: https://poc.biu.life/ti/BcNyyEhwFgqD9hH7bqkxkaUkTarRTgInyqFqw_-q9UjIA2KHrhzZkibq6iyoLXDqRPeb52Rf8RYRAlP-Y8ez7TlnDw
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/zipkin-config-exposure.yaml
- https://www.baeldung.com/tracing-services-with-zipkin
- https://stackoverflow.com/questions/75758772/how-to-configure-zipkin-baseurl-in-springboot-3
- https://zipkin.io/
- https://docs.spring.io/spring-boot/docs/current/api/org/springframework/boot/actuate/autoconfigure/tracing/zipkin/ZipkinProperties.html
- https://www.linode.com/docs/guides/zipkin-server-configuration-using-docker-and-mysql/
- https://skywalking.apache.org/docs/main/next/en/setup/backend/zipkin-trace/
- https://www.sentinelone.com/blog/zipkin-tutorial-distributed-tracing/
---

# zipkin-config-exposure: Zipkin Configuration - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BcNyyEhwFgqD9hH7bqkxkaUkTarRTgInyqFqw_-q9UjIA2KHrhzZkibq6iyoLXDqRPeb52Rf8RYRAlP-Y8ez7TlnDw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：zipkin-config-exposure
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

Detected the exposure of the Zipkin configuration endpoint (/config.json), which may reveal internal configuration details.

## PoC

```yaml
id: zipkin-config-exposure

info:
  name: Zipkin Configuration - Exposure
  author: theamanrawat
  severity: low
  description: |
    Detected the exposure of the Zipkin configuration endpoint (/config.json), which may reveal internal configuration details.
  reference:
    - https://zipkin.io/
  tags: zipkin,exposure,config,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/config.json"
      - "{{BaseURL}}/zipkin/config.json"

    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"queryLimit":'
          - '"environment":'
          - '"instrumented":'
          - '"defaultLookback":'
        condition: and

      - type: word
        part: header
        words:
          - "application/json"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022023ab9295912731f90886eadff28bf528100f893626b0456f2719c0318e83483d0221009b69f2688fff9d11fec7f7d4992839fdf6f0cceedc751541352afeddd2517d37:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_zipkin-config-exposure-zipkin-configuration-exposure.yaml`](../../pocs/2026/2026_zipkin-config-exposure-zipkin-configuration-exposure.yaml)


## 参考链接

- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/zipkin-config-exposure.yaml
- https://www.baeldung.com/tracing-services-with-zipkin
- https://stackoverflow.com/questions/75758772/how-to-configure-zipkin-baseurl-in-springboot-3
- https://zipkin.io/
- https://docs.spring.io/spring-boot/docs/current/api/org/springframework/boot/actuate/autoconfigure/tracing/zipkin/ZipkinProperties.html
- https://www.linode.com/docs/guides/zipkin-server-configuration-using-docker-and-mysql/
- https://skywalking.apache.org/docs/main/next/en/setup/backend/zipkin-trace/
- https://www.sentinelone.com/blog/zipkin-tutorial-distributed-tracing/
