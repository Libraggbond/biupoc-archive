---
title: 'msmtp-config: Msmtp - Config Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: msmtp config
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/msmtp-config.yaml
biupoc_url: https://poc.biu.life/ti/6H74ziZQG4Q41tEDwiRcXSRhEwqVhFicujuEeoL51IanYlGioV01k5QXFtg-JXh5ZP7RRvbXfg
references:
- https://www.akto.io/test/sensitive-configuration-files-listing
- https://www.akto.io/test/config-file-exposure
- https://www.akto.io/test/firebase-config-exposure
- https://www.akto.io/test/dockerfile-hidden-disclosure
- https://www.akto.io/test/dockercompose-yml-exposure
- https://www.akto.io/test/ftp-credentials-exposure
- https://www.akto.io/test/apache-config-file-disclosure
- https://www.akto.io/test/nginx-config-file-disclosure
- https://www.akto.io/test/spring-boot-configuration-properties-actuator-exposed
- https://www.scribd.com/document/750003702/nykaa
---

# msmtp-config: Msmtp - Config Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6H74ziZQG4Q41tEDwiRcXSRhEwqVhFicujuEeoL51IanYlGioV01k5QXFtg-JXh5ZP7RRvbXfg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：msmtp config
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Msmtp configuration was discovered.

## PoC

```yaml
id: msmtp-config

info:
  name: Msmtp - Config Exposure
  author: geeknik
  severity: high
  description: Msmtp configuration was discovered.
  reference:
    - https://wiki.archlinux.org/title/Msmtp
  metadata:
    verified: true
    max-request: 1
  tags: exposure,msmtp,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.msmtprc"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'account'
          - 'host'
          - 'from'
          - 'auth'
          - 'tls'
        condition: and

      - type: word
        part: header
        words:
          - 'text/plain'
          - 'octet-stream'
        condition: or

      - type: status
        status:
          - 200
# digest: 480a00453043021f3d77bbd9df375e5aefe187e3ab15b28afedddc32f930bf420c5400a65f10a6022018ffdac74f35c2640ed28929f6ba08864e1b54a54a3ef1549515049dd0ab9345:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_msmtp-config-msmtp-config-exposure.yaml`](../../pocs/2025/2025_msmtp-config-msmtp-config-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/msmtp-config.yaml
- https://www.akto.io/test/sensitive-configuration-files-listing
- https://www.akto.io/test/config-file-exposure
- https://www.akto.io/test/firebase-config-exposure
- https://www.akto.io/test/dockerfile-hidden-disclosure
- https://www.akto.io/test/dockercompose-yml-exposure
- https://www.akto.io/test/ftp-credentials-exposure
- https://www.akto.io/test/apache-config-file-disclosure
- https://www.akto.io/test/nginx-config-file-disclosure
- https://www.akto.io/test/spring-boot-configuration-properties-actuator-exposed
- https://www.scribd.com/document/750003702/nykaa
